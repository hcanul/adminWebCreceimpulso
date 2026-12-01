<?php

namespace App\Http\Controllers\Api;

use App\Domains\Documents\Actions\SaveDocumentProfileAction;
use App\Domains\Documents\Services\DocumentProfiles;
use App\Http\Controllers\Controller;
use App\Models\Branch;
use Illuminate\Http\Request;

final class DocumentProfileController extends Controller
{
    public function show(string $scope, DocumentProfiles $profiles)
    {
        if ($scope !== 'general') {
            Branch::findOrFail($scope);
        }

        return response()->json(['profile' => $profiles->read($scope), 'effective' => $profiles->resolved($scope)])->header('Cache-Control', 'private, no-store');
    }

    public function save(Request $request, string $scope, SaveDocumentProfileAction $action)
    {
        $rules = ['version' => 'required|integer|min:0', 'use_general' => 'required|boolean', 'fields' => 'required|array:'.implode(',', DocumentProfiles::FIELDS)];
        foreach (DocumentProfiles::FIELDS as $field) {
            $rules['fields.'.$field] = 'present|nullable|string|max:600';
        }
        $rules['payment_control'] = 'sometimes|array:'.implode(',', DocumentProfiles::CONTROL_PHONES).',bank_accounts';
        foreach (DocumentProfiles::CONTROL_PHONES as $field) {
            $rules['payment_control.'.$field] = 'sometimes|nullable|string|max:60';
        }
        $rules['payment_control.bank_accounts'] = 'sometimes|array|max:10';
        $rules['payment_control.bank_accounts.*'] = 'required|array:bank,holder,account,clabe';
        $rules['payment_control.bank_accounts.*.bank'] = 'required|string|max:100';
        $rules['payment_control.bank_accounts.*.holder'] = 'present|nullable|string|max:150';
        $rules['payment_control.bank_accounts.*.account'] = 'present|nullable|string|max:40|required_without:payment_control.bank_accounts.*.clabe';
        $rules['payment_control.bank_accounts.*.clabe'] = 'present|nullable|digits:18|required_without:payment_control.bank_accounts.*.account';
        $data = $request->validate($rules);
        $data['version'] = (int) $data['version'];
        $action->execute($request->user(), $scope, $data);

        return $this->show($scope, app(DocumentProfiles::class));
    }
}
