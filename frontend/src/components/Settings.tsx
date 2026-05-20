import { useI18n } from '../i18n';

export function SettingsPage() {
  const { language, setLanguage, t } = useI18n();
  const biometricMode = (import.meta.env.VITE_BIOMETRIC_MODE || 'real').toLowerCase();

  return (
    <div className="space-y-6 pb-12">
      <header>
        <h1 className="text-3xl font-bold text-white mb-2 tracking-tight">{t('settingsTitle')}</h1>
        <p className="text-gray-400">{t('settingsSubtitle')}</p>
      </header>

      <div className="glass-panel p-6 space-y-5">
        <div>
          <label className="block text-sm text-gray-300 mb-2">{t('language')}</label>
          <select
            className="rounded-lg bg-surface border border-border px-3 py-2 text-white"
            value={language}
            onChange={(e) => setLanguage(e.target.value as 'tr' | 'en')}
          >
            <option value="tr">Turkce</option>
            <option value="en">English</option>
          </select>
        </div>

        <div>
          <p className="text-sm text-gray-300">{t('biometricMode')}</p>
          <p className="text-white mt-1">{biometricMode === 'real' ? t('realMode') : t('templateMode')}</p>
        </div>
      </div>
    </div>
  );
}
