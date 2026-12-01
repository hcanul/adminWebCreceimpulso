<?php

namespace App\Domains\Documents\Actions;

use App\Domains\Documents\Services\PaymentControl;
use App\Models\LoanApplication;
use App\Models\User;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;

final class IssuePaymentControlAction
{
    /** Source access and transaction are managed by IssueDocumentAction. */
    public function execute(User $actor, LoanApplication $loan): string
    {
        $snapshot = app(PaymentControl::class)->snapshot($loan);
        $base = ['source_type' => 'credit', 'source_id' => $loan->id, 'kind' => 'payment_control', 'template_version' => 1];
        $last = DB::table('document_versions')->where($base)->orderByDesc('source_version')->first();
        if ($last) {
            $stored = json_decode($last->snapshot, true, flags: JSON_THROW_ON_ERROR);
            unset($stored['source_version']);
            if ($stored === $snapshot) {
                return $last->id;
            }
        }
        $snapshot['source_version'] = ($last?->source_version ?? 0) + 1;
        $id = (string) Str::uuid();
        $issued = now('America/Cancun')->toDateTimeString();
        $html = view('documents.reference.payment-control', compact('snapshot', 'id', 'issued'))->render();
        DB::table('document_versions')->insert($base + ['id' => $id, 'source_version' => $snapshot['source_version'], 'branch_id' => $loan->branch_id,
            'actor_id' => $actor->id, 'actor_name' => $actor->name, 'snapshot' => json_encode($snapshot, JSON_THROW_ON_ERROR),
            'html' => $html, 'sha256' => hash('sha256', $html), 'created_at' => now()]);

        return $id;
    }
}
