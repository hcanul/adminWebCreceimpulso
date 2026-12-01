<?php

namespace App\Domains\Documents\Services;

use Illuminate\Support\Facades\DB;

final class DocumentProfiles
{
    public const FIELDS = ['legal_address', 'representative_name', 'representative_position', 'payment_place', 'signing_place'];

    public const CONTROL_PHONES = ['complaints_phone', 'advisor_phone', 'manager_phone', 'regional_phone'];

    public static function emptyPaymentControl(): array
    {
        return array_fill_keys(self::CONTROL_PHONES, '') + ['bank_accounts' => []];
    }

    public function read(string $scope): array
    {
        $row = DB::table('document_profiles')->where('scope', $scope)->first();
        $fields = $row ? json_decode($row->fields, true, 512, JSON_THROW_ON_ERROR) : [];

        return ['scope' => $scope, 'version' => $row?->version ?? 0, 'use_general' => (bool) ($row?->use_general ?? true), 'fields' => array_merge(array_fill_keys(self::FIELDS, ''), array_intersect_key($fields, array_flip(self::FIELDS))), 'payment_control' => array_replace(self::emptyPaymentControl(), $fields['_payment_control'] ?? [])];
    }

    public function resolved(string $branch): array
    {
        $local = $this->read($branch);
        $profile = $local['use_general'] ? $this->read('general') : $local;

        return ['source' => $profile['scope'], 'version' => $profile['version'], 'payment_control' => $profile['payment_control'], 'fields' => $profile['fields'],
            'missing' => array_keys(array_filter($profile['fields'], fn ($value) => trim($value) === ''))];
    }
}
