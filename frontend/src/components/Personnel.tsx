import { useEffect, useState } from 'react';
import { api } from '../api';
import { useI18n } from '../i18n';

type Employee = {
  id: number;
  full_name: string;
  employee_no: string;
  department: string;
};

export function Personnel() {
  const { t } = useI18n();
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [loading, setLoading] = useState(false);
  const [form, setForm] = useState({ full_name: '', employee_no: '', department: '' });

  const loadEmployees = async () => {
    setLoading(true);
    const response = await api.get<Employee[]>('/employees/');
    setEmployees(response.data);
    setLoading(false);
  };

  useEffect(() => {
    loadEmployees();
  }, []);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    await api.post('/employees/', form);
    setForm({ full_name: '', employee_no: '', department: '' });
    await loadEmployees();
  };

  return (
    <div className="space-y-6 pb-12">
      <header>
        <h1 className="text-3xl font-bold text-white mb-2 tracking-tight">{t('personnelTitle')}</h1>
        <p className="text-gray-400">{t('personnelSubtitle')}</p>
      </header>

      <form onSubmit={submit} className="glass-panel p-6 grid grid-cols-1 md:grid-cols-4 gap-4 items-end">
        <div>
          <label className="text-sm text-gray-300">{t('fullName')}</label>
          <input
            className="mt-1 w-full rounded-lg bg-surface border border-border px-3 py-2 text-white"
            value={form.full_name}
            onChange={(e) => setForm((prev) => ({ ...prev, full_name: e.target.value }))}
            required
          />
        </div>
        <div>
          <label className="text-sm text-gray-300">{t('employeeNo')}</label>
          <input
            className="mt-1 w-full rounded-lg bg-surface border border-border px-3 py-2 text-white"
            value={form.employee_no}
            onChange={(e) => setForm((prev) => ({ ...prev, employee_no: e.target.value }))}
            required
          />
        </div>
        <div>
          <label className="text-sm text-gray-300">{t('department')}</label>
          <input
            className="mt-1 w-full rounded-lg bg-surface border border-border px-3 py-2 text-white"
            value={form.department}
            onChange={(e) => setForm((prev) => ({ ...prev, department: e.target.value }))}
            required
          />
        </div>
        <button className="bg-primary hover:bg-primary-hover text-white px-4 py-2 rounded-lg font-medium">
          {t('save')}
        </button>
      </form>

      <div className="glass-panel p-6">
        {loading ? (
          <p className="text-gray-300">{t('loading')}</p>
        ) : employees.length === 0 ? (
          <p className="text-gray-400">{t('noPersonnel')}</p>
        ) : (
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="border-b border-border text-sm text-gray-400">
                <th className="pb-3 font-medium">{t('fullName')}</th>
                <th className="pb-3 font-medium">{t('employeeNo')}</th>
                <th className="pb-3 font-medium">{t('department')}</th>
              </tr>
            </thead>
            <tbody>
              {employees.map((employee) => (
                <tr key={employee.id} className="border-b border-border/50">
                  <td className="py-3 text-white">{employee.full_name}</td>
                  <td className="py-3 text-gray-300">{employee.employee_no}</td>
                  <td className="py-3 text-gray-300">{employee.department}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
