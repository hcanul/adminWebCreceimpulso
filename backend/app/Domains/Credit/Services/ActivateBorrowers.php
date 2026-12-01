<?php

namespace App\Domains\Credit\Services;

use App\Models\Client;
use App\Models\LoanApplication;
use App\Models\User;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;

final class ActivateBorrowers
{
    /** Called inside the delivery/contract transaction; existing active, overdue and archived states stay intact. */
    public function execute(User $actor, LoanApplication $loan): void
    {
        abort_unless($loan->status === 'entregado' && $loan->approved_snapshot, 409);
        $ids = array_column($loan->approved_snapshot['members'], 'client_id');
        $clients = Client::whereIn('id', $ids)->where('branch_id', $loan->branch_id)->orderBy('id')->lockForUpdate()->get();
        foreach ($clients as $client) {
            if ($client->status !== 'prospecto') continue;
            $client->forceFill(['status' => 'activo', 'version' => $client->version + 1])->save();
            DB::table('access_audits')->insert([
                'id' => (string) Str::uuid(), 'actor_id' => $actor->id, 'subject_type' => 'client',
                'subject_id' => $client->id, 'action' => 'client_activated',
                'changes' => json_encode(['from' => 'prospecto', 'to' => 'activo', 'loan_application_id' => $loan->id], JSON_THROW_ON_ERROR),
                'created_at' => now(),
            ]);
        }
    }
}
