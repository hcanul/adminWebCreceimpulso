import { api } from './http';
export interface PaymentControlSettings {
  complaints_phone: string;
  advisor_phone: string;
  manager_phone: string;
  regional_phone: string;
  bank_accounts: Array<{ bank: string; holder: string; account: string; clabe: string }>;
}
export function emptyPaymentControl(): PaymentControlSettings {
  return {
    complaints_phone: '',
    advisor_phone: '',
    manager_phone: '',
    regional_phone: '',
    bank_accounts: [],
  };
}
export interface DocumentProfile {
  payment_control: PaymentControlSettings;
  scope: string;
  version: number;
  use_general: boolean;
  fields: {
    legal_address: string;
    representative_name: string;
    representative_position: string;
    payment_place: string;
    signing_place: string;
  };
}
export interface ProfileResult {
  profile: DocumentProfile;
  effective: {
    source: string;
    version: number;
    fields: DocumentProfile['fields'];
    payment_control: PaymentControlSettings;
    missing: string[];
  };
}
export const documentProfilesService = {
  async get(scope: string, signal: AbortSignal) {
    return (await api.get<ProfileResult>(`/administration/document-profiles/${scope}`, { signal }))
      .data;
  },
  async save(profile: DocumentProfile) {
    return (
      await api.put<ProfileResult>(`/administration/document-profiles/${profile.scope}`, profile)
    ).data;
  },
  async branches(signal: AbortSignal) {
    return (
      await api.get<{ branches: { id: string; name: string }[] }>('/administration/options', {
        signal,
      })
    ).data.branches;
  },
};
