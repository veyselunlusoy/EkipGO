import { Users, UserCheck, Clock, AlertTriangle } from 'lucide-react';
import { motion } from 'framer-motion';

export function Dashboard() {
  const stats = [
    { title: 'Total Personnel', value: '248', icon: Users, color: 'text-blue-500', bg: 'bg-blue-500/10' },
    { title: 'Present Today', value: '215', icon: UserCheck, color: 'text-emerald-500', bg: 'bg-emerald-500/10' },
    { title: 'Late Arrivals', value: '12', icon: Clock, color: 'text-amber-500', bg: 'bg-amber-500/10' },
    { title: 'Offline Devices', value: '1', icon: AlertTriangle, color: 'text-rose-500', bg: 'bg-rose-500/10' },
  ];

  const recentLogs = [
    { id: 1, name: 'Ahmet Yılmaz', dept: 'Engineering', time: '08:45 AM', status: 'On Time' },
    { id: 2, name: 'Ayşe Kaya', dept: 'HR', time: '09:12 AM', status: 'Late' },
    { id: 3, name: 'Mehmet Demir', dept: 'Sales', time: '08:55 AM', status: 'On Time' },
  ];

  return (
    <div className="space-y-8 pb-12">
      <header className="mb-10">
        <h1 className="text-3xl font-bold text-white mb-2 tracking-tight">Overview</h1>
        <p className="text-gray-400">Welcome back. Here's what's happening today.</p>
      </header>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat, idx) => (
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: idx * 0.1 }}
            key={stat.title} 
            className="glass-panel p-6 flex items-start justify-between group hover:border-primary/50 transition-colors"
          >
            <div>
              <p className="text-sm text-gray-400 mb-1">{stat.title}</p>
              <h3 className="text-3xl font-bold text-white tracking-tight">{stat.value}</h3>
            </div>
            <div className={`p-3 rounded-xl ${stat.bg} ${stat.color}`}>
              <stat.icon className="w-6 h-6" />
            </div>
          </motion.div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <motion.div 
           initial={{ opacity: 0, y: 20 }}
           animate={{ opacity: 1, y: 0 }}
           transition={{ delay: 0.4 }}
           className="lg:col-span-2 glass-panel p-6"
        >
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-xl font-semibold text-white tracking-tight">Recent Activity</h2>
            <button className="text-sm text-primary hover:text-primary-hover">View all</button>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="border-b border-border text-sm text-gray-400">
                  <th className="pb-3 font-medium">Personnel</th>
                  <th className="pb-3 font-medium">Department</th>
                  <th className="pb-3 font-medium">Time</th>
                  <th className="pb-3 font-medium">Status</th>
                </tr>
              </thead>
              <tbody>
                {recentLogs.map((log) => (
                  <tr key={log.id} className="border-b border-border/50 hover:bg-surface/50 transition-colors">
                    <td className="py-4 text-white font-medium">{log.name}</td>
                    <td className="py-4 text-gray-400">{log.dept}</td>
                    <td className="py-4 text-gray-300">{log.time}</td>
                    <td className="py-4">
                      <span className={`px-2.5 py-1 rounded-full text-xs font-medium ${
                        log.status === 'On Time' ? 'bg-emerald-500/10 text-emerald-500' : 'bg-amber-500/10 text-amber-500'
                      }`}>
                        {log.status}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </motion.div>

        <motion.div 
           initial={{ opacity: 0, y: 20 }}
           animate={{ opacity: 1, y: 0 }}
           transition={{ delay: 0.5 }}
           className="glass-panel p-6"
        >
          <h2 className="text-xl font-semibold text-white tracking-tight mb-6">Device Status</h2>
          <div className="space-y-4">
            <div className="flex items-center justify-between p-4 rounded-xl bg-surface border border-border">
              <div className="flex items-center gap-3">
                <div className="relative">
                  <div className="w-3 h-3 rounded-full bg-emerald-500"></div>
                  <div className="absolute inset-0 rounded-full bg-emerald-500 animate-ping opacity-75"></div>
                </div>
                <div>
                  <p className="text-sm font-medium text-white">Main Entrance (A600)</p>
                  <p className="text-xs text-gray-400">Online</p>
                </div>
              </div>
            </div>
            
            <div className="flex items-center justify-between p-4 rounded-xl bg-surface border border-border opacity-60 grayscale">
              <div className="flex items-center gap-3">
                <div className="w-3 h-3 rounded-full bg-rose-500"></div>
                <div>
                  <p className="text-sm font-medium text-white">Back Door (A600)</p>
                  <p className="text-xs text-rose-400">Offline - 2 hrs ago</p>
                </div>
              </div>
            </div>
          </div>
        </motion.div>
      </div>
    </div>
  );
}
