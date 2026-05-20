import { NavLink } from 'react-router-dom';
import { LayoutDashboard, Users, Fingerprint, Settings, LogOut } from 'lucide-react';
import { motion } from 'framer-motion';
import { useI18n } from '../i18n';

export function Sidebar() {
  const { t } = useI18n();
  const links = [
    { name: t('dashboard'), path: '/', icon: LayoutDashboard },
    { name: t('personnel'), path: '/personnel', icon: Users },
    { name: t('enrollment'), path: '/enrollment', icon: Fingerprint },
    { name: t('settings'), path: '/settings', icon: Settings },
  ];

  return (
    <div className="w-64 glass-panel border-l-0 border-y-0 rounded-none flex flex-col justify-between p-4 z-20 shadow-2xl">
      <div>
        <div className="flex items-center gap-3 px-4 py-6 mb-8">
          <div className="w-8 h-8 rounded-lg bg-primary flex items-center justify-center text-white font-bold">E</div>
          <h1 className="text-xl font-semibold tracking-tight text-white">EkipGO</h1>
        </div>
        
        <nav className="space-y-2">
          {links.map((link) => {
            const Icon = link.icon;
            return (
              <NavLink
                key={link.name}
                to={link.path}
                className={({ isActive }) =>
                  `flex items-center gap-3 px-4 py-3 rounded-xl transition-all duration-200 ${
                    isActive 
                      ? 'bg-primary/10 text-primary font-medium' 
                      : 'text-gray-400 hover:text-gray-200 hover:bg-surface'
                  }`
                }
              >
                {({ isActive }) => (
                  <>
                    <Icon className="w-5 h-5" />
                    <span>{link.name}</span>
                    {isActive && (
                      <motion.div
                        layoutId="active-indicator"
                        className="absolute left-0 w-1 h-8 bg-primary rounded-r-full"
                        initial={false}
                        transition={{ type: "spring", stiffness: 300, damping: 30 }}
                      />
                    )}
                  </>
                )}
              </NavLink>
            );
          })}
        </nav>
      </div>

      <div className="pt-4 border-t border-border">
        <button className="flex items-center gap-3 px-4 py-3 rounded-xl w-full text-gray-400 hover:text-red-400 hover:bg-red-400/10 transition-colors">
          <LogOut className="w-5 h-5" />
          <span>{t('logout')}</span>
        </button>
      </div>
    </div>
  );
}
