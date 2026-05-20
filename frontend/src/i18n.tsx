import { createContext, useContext, useMemo, useState, type ReactNode } from 'react';

export type Language = 'tr' | 'en';

type Dict = Record<string, string>;

const translations: Record<Language, Dict> = {
  tr: {
    dashboard: 'Panel',
    personnel: 'Personel',
    enrollment: 'Kayıt',
    settings: 'Ayarlar',
    logout: 'Cikis',
    personnelTitle: 'Personel',
    personnelSubtitle: 'Personelleri listeleyin ve yeni personel ekleyin.',
    addPersonnel: 'Personel Ekle',
    fullName: 'Ad Soyad',
    employeeNo: 'Sicil No',
    department: 'Departman',
    save: 'Kaydet',
    loading: 'Yukleniyor...',
    noPersonnel: 'Henuz personel yok.',
    settingsTitle: 'Ayarlar',
    settingsSubtitle: 'Dil ve biyometrik ayarlarini yonetin.',
    language: 'Dil',
    biometricMode: 'Biyometrik Mod',
    realMode: 'Gercek Mod',
    templateMode: 'Template Mod',
    enrollmentTitle: 'Biyometrik Kayit',
    enrollmentSubtitle: 'Calisan icin yeni parmak izi kaydi olusturun.',
    readyToScan: 'Tarama icin hazir',
    startCapture: 'Taramayi Baslat',
    captureSuccess: 'Tarama Basarili',
    addAnother: 'Bir Tane Daha',
    completeRegistration: 'Kaydi Tamamla',
  },
  en: {
    dashboard: 'Dashboard',
    personnel: 'Personnel',
    enrollment: 'Enrollment',
    settings: 'Settings',
    logout: 'Logout',
    personnelTitle: 'Personnel',
    personnelSubtitle: 'List employees and create a new employee.',
    addPersonnel: 'Add Personnel',
    fullName: 'Full Name',
    employeeNo: 'Employee No',
    department: 'Department',
    save: 'Save',
    loading: 'Loading...',
    noPersonnel: 'No personnel yet.',
    settingsTitle: 'Settings',
    settingsSubtitle: 'Manage language and biometric options.',
    language: 'Language',
    biometricMode: 'Biometric Mode',
    realMode: 'Real Mode',
    templateMode: 'Template Mode',
    enrollmentTitle: 'Biometric Enrollment',
    enrollmentSubtitle: 'Register a new fingerprint for an employee.',
    readyToScan: 'Ready to Scan',
    startCapture: 'Start Capture',
    captureSuccess: 'Capture Successful',
    addAnother: 'Add Another',
    completeRegistration: 'Complete Registration',
  },
};

type I18nContextType = {
  language: Language;
  setLanguage: (language: Language) => void;
  t: (key: string) => string;
};

const I18nContext = createContext<I18nContextType | null>(null);

export function I18nProvider({ children }: { children: ReactNode }) {
  const [language, setLanguage] = useState<Language>('tr');
  const value = useMemo<I18nContextType>(
    () => ({
      language,
      setLanguage,
      t: (key: string) => translations[language][key] ?? key,
    }),
    [language],
  );
  return <I18nContext.Provider value={value}>{children}</I18nContext.Provider>;
}

export function useI18n() {
  const ctx = useContext(I18nContext);
  if (!ctx) throw new Error('useI18n must be used within I18nProvider');
  return ctx;
}
