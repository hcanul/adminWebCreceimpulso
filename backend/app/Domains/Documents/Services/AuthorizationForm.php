<?php

namespace App\Domains\Documents\Services;

use App\Models\LoanApplication;
use App\Models\Team;

/** A blank next-cycle worksheet; never copies a current approval into a new request. */
final class AuthorizationForm
{
    public function available(Team $team): bool
    {
        return ! LoanApplication::withTrashed()->where('team_id', $team->id)->where('branch_id', $team->branch_id)->where('status', 'entregado')->exists();
    }

    public function snapshot(Team $team, ?LoanApplication $source = null): array
    {
        abort_unless($this->available($team), 409, 'El acta para el siguiente ciclo se emite al terminar el crédito vigente.');
        $history = LoanApplication::withTrashed()->where('team_id', $team->id)->where('branch_id', $team->branch_id)
            ->where('status', 'pagado')->whereNotNull('approved_snapshot');
        // A historical source must never use a later cycle as its previous credit.
        if ($source && $source->status === 'pagado') {
            $history->where(fn ($q) => $q->where('created_at', '<', $source->created_at)
                ->orWhere(fn ($q) => $q->where('created_at', $source->created_at)->where('id', '<=', $source->id)));
        } elseif ($source) {
            $history->where('created_at', '<=', $source->created_at)->where('id', '!=', $source->id);
        }
        $previousCycle = (clone $history)->count();
        $previous = $history->orderByDesc('created_at')->orderByDesc('id')->first();
        $previousMembers = collect($previous?->approved_snapshot['members'] ?? [])->keyBy('client_id');
        $team->load(['branch', 'memberships.client']);
        $members = $team->memberships->sortBy('id')->map(function ($membership) use ($previousMembers) {
            $client = $membership->client;
            if (! $client) {
                return null;
            }
            $prior = $previousMembers->get($membership->client_id);

            return ['client_id' => $client->id, 'folio' => $client->folio,
                'name' => trim($client->first_name.' '.$client->last_name),
                'previous_amount' => $prior['amount_approved'] ?? '0.00'];
        })->filter()->values()->all();
        abort_unless(count($members), 422, 'Incorpora integrantes al grupo antes de imprimir el acta.');

        return ['purpose' => 'next_cycle_application', 'branch' => $team->branch?->name, 'group' => $team->name,
            'previous_cycle' => $previousCycle, 'new_cycle' => $previousCycle + 1,
            'previous_credit_id' => $previous?->id, 'previous_rate' => $previous?->approved_snapshot['rate'] ?? null,
            'members' => $members];
    }
}
