<?php

namespace App\Domains\Documents\Services;

use App\Domains\Credit\Services\CreditCalculator;
use App\Domains\Credit\Services\CreditDisbursement;
use App\Models\LoanApplication;
use App\Models\Team;
use App\Models\User;
use Illuminate\Support\Facades\DB;

/** Fixed conditions and blank weekly boxes for the printed group payment control. */
final class PaymentControl
{
    public function snapshot(LoanApplication $loan): array
    {
        abort_unless($loan->approved_at && $loan->approved_snapshot, 409, 'Primero autoriza el crédito.');
        $terms = $loan->approved_snapshot;
        $first = $terms['first_due_on'] ?? null;
        abort_unless($first, 409, 'La autorización histórica no contiene la fecha del primer pago. Consulta el estado de cuenta.');
        $team = Team::withTrashed()->with('branch')->findOrFail($loan->team_id);
        $schedule = collect(app(CreditDisbursement::class)->schedule($terms, $first))->unique('number')->values()->map(fn ($row) => ['number' => $row['number'], 'due_on' => $row['due_on']])->all();
        abort_unless(count($schedule) === 16, 409, 'El control requiere el calendario completo de 16 semanas.');
        $profiles = app(DocumentProfiles::class)->resolved($loan->branch_id);
        $bank = in_array($terms['repayment_method'], ['bank_deposit', 'bank_transfer'], true);
        $control = $profiles['payment_control'];
        // Cash-mode documents must not expose banking details, even in their stored snapshot.
        if (! $bank) {
            $control['bank_accounts'] = [];
        }
        $previous = LoanApplication::withTrashed()->where('team_id', $loan->team_id)->where('branch_id', $loan->branch_id)
            ->whereIn('status', ['entregado', 'pagado'])->where('id', '!=', $loan->id)
            ->where(fn ($q) => $q->where('created_at', '<', $loan->created_at)->orWhere(fn ($q) => $q->where('created_at', $loan->created_at)->where('id', '<', $loan->id)))->count();
        $members = array_map(fn ($member) => ['client_id' => $member['client_id'], 'name' => $member['name'], 'folio' => $member['folio'],
            'role_in_group' => $member['role_in_group'], 'base' => $member['estimate']['guarantee'], 'weekly_payment' => $member['estimate']['weekly_payment']], $terms['members']);

        return ['purpose' => 'blank_weekly_payment_control', 'authorization_version' => $loan->authorization_version,
            'branch' => $team->branch?->name, 'group' => $team->name, 'folio' => $loan->folio,
            'promoter' => User::find($loan->promoter_id)?->name,
            'cycle' => $previous + 1, 'start_on' => DB::table('credit_disbursements')->where('loan_application_id', $loan->id)->value('disbursed_on'),
            'schedule' => $schedule, 'members' => $members,
            'weekly_total' => CreditCalculator::money(array_sum(array_map(fn ($member) => CreditCalculator::scaled($member['weekly_payment']), $members))),
            'bank_payment' => $bank, 'control_settings' => $control];
    }
}
