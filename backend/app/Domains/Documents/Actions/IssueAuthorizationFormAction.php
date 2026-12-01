<?php

namespace App\Domains\Documents\Actions;

use App\Domains\Documents\Services\AuthorizationForm;
use App\Models\Team;
use App\Models\User;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;

final class IssueAuthorizationFormAction
{
    /** Called inside IssueDocumentAction's transaction, after its source access check. */
    public function execute(User $actor, string $type, $source): string
    {
        abort_unless(in_array($type, ['team', 'credit'], true), 422);
        $team = Team::whereKey($type === 'team' ? $source->id : $source->team_id)->lockForUpdate()->firstOrFail();
        $snapshot = app(AuthorizationForm::class)->snapshot($team, $type === 'credit' ? $source : null);
        $base = ['source_type' => $type, 'source_id' => $source->id, 'kind' => 'authorization', 'template_version' => 3];
        $last = DB::table('document_versions')->where($base)->orderByDesc('source_version')->first();
        if ($last) {
            $stored = json_decode($last->snapshot, true, flags: JSON_THROW_ON_ERROR);
            unset($stored['source_version']);
            if ($stored === $snapshot) {
                return $last->id;
            }
        }
        $version = ($last?->source_version ?? 0) + 1;
        $snapshot['source_version'] = $version;
        $id = (string) Str::uuid();
        $issued = now('America/Cancun')->toDateTimeString();
        $html = view('documents.reference.authorization', compact('snapshot', 'id', 'issued'))->render();
        DB::table('document_versions')->insert($base + ['id' => $id, 'source_version' => $version,
            'branch_id' => $team->branch_id, 'actor_id' => $actor->id, 'actor_name' => $actor->name,
            'snapshot' => json_encode($snapshot, JSON_THROW_ON_ERROR), 'html' => $html,
            'sha256' => hash('sha256', $html), 'created_at' => now()]);

        return $id;
    }
}
