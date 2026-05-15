import { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Fingerprint, CheckCircle, AlertCircle, RefreshCw } from 'lucide-react';

export function Enrollment() {
  const [step, setStep] = useState(1);
  const [quality, setQuality] = useState(0);
  const [status, setStatus] = useState<'idle' | 'capturing' | 'success' | 'error'>('idle');

  const startCapture = () => {
    setStatus('capturing');
    // Simulate capture process
    let currentQuality = 0;
    const interval = setInterval(() => {
      currentQuality += Math.floor(Math.random() * 15) + 5;
      if (currentQuality >= 85) {
        clearInterval(interval);
        setQuality(85);
        setStatus('success');
      } else {
        setQuality(currentQuality);
      }
    }, 500);
  };

  return (
    <div className="max-w-3xl mx-auto py-12">
      <header className="mb-10 text-center">
        <h1 className="text-3xl font-bold text-white mb-2 tracking-tight">Biometric Enrollment</h1>
        <p className="text-gray-400">Register a new fingerprint for an employee.</p>
      </header>

      <div className="glass-panel p-8">
        <div className="flex justify-between items-center mb-12 relative">
          <div className="absolute left-0 right-0 top-1/2 h-0.5 bg-border -z-10" />
          {[1, 2, 3].map((s) => (
            <div key={s} className={`w-10 h-10 rounded-full flex items-center justify-center font-semibold text-sm transition-colors ${
              step >= s ? 'bg-primary text-white border-4 border-surface' : 'bg-surface border-4 border-surface text-gray-500'
            }`}>
              {s}
            </div>
          ))}
        </div>

        <div className="min-h-[300px] flex flex-col items-center justify-center">
          <AnimatePresence mode="wait">
            {status === 'idle' && (
              <motion.div 
                key="idle"
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                exit={{ opacity: 0, scale: 0.9 }}
                className="text-center"
              >
                <div className="w-24 h-24 mx-auto rounded-full bg-surface border border-border flex items-center justify-center mb-6">
                  <Fingerprint className="w-10 h-10 text-gray-400" />
                </div>
                <h3 className="text-xl font-medium text-white mb-2">Ready to Scan</h3>
                <p className="text-gray-400 mb-8 max-w-sm mx-auto">Please select the employee and ensure the Aratek A600 device is connected.</p>
                <button 
                  onClick={startCapture}
                  className="bg-primary hover:bg-primary-hover text-white px-6 py-2.5 rounded-xl font-medium transition-colors"
                >
                  Start Capture
                </button>
              </motion.div>
            )}

            {status === 'capturing' && (
              <motion.div 
                key="capturing"
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                exit={{ opacity: 0, scale: 0.9 }}
                className="text-center w-full max-w-sm"
              >
                <div className="relative w-32 h-32 mx-auto mb-8">
                  <motion.div 
                    animate={{ rotate: 360 }} 
                    transition={{ duration: 3, repeat: Infinity, ease: "linear" }}
                    className="absolute inset-0 rounded-full border-2 border-primary/20 border-t-primary"
                  />
                  <div className="absolute inset-0 flex items-center justify-center">
                    <Fingerprint className="w-12 h-12 text-primary animate-pulse" />
                  </div>
                </div>
                
                <h3 className="text-xl font-medium text-white mb-4">Place finger on scanner</h3>
                
                <div className="bg-surface rounded-full h-3 w-full overflow-hidden border border-border">
                  <motion.div 
                    className="h-full bg-primary"
                    initial={{ width: 0 }}
                    animate={{ width: `${quality}%` }}
                    transition={{ type: "spring", stiffness: 50 }}
                  />
                </div>
                <p className="text-sm text-gray-400 mt-2 text-right">Quality: {quality}%</p>
              </motion.div>
            )}

            {status === 'success' && (
              <motion.div 
                key="success"
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                className="text-center"
              >
                <div className="w-24 h-24 mx-auto rounded-full bg-emerald-500/10 flex items-center justify-center mb-6">
                  <CheckCircle className="w-12 h-12 text-emerald-500" />
                </div>
                <h3 className="text-xl font-medium text-white mb-2">Capture Successful</h3>
                <p className="text-gray-400 mb-8">Fingerprint template has been securely saved.</p>
                
                <div className="flex justify-center gap-4">
                  <button 
                    onClick={() => { setStatus('idle'); setQuality(0); }}
                    className="bg-surface hover:bg-surface/80 border border-border text-white px-6 py-2.5 rounded-xl font-medium transition-colors"
                  >
                    Add Another
                  </button>
                  <button className="bg-primary hover:bg-primary-hover text-white px-6 py-2.5 rounded-xl font-medium transition-colors">
                    Complete Registration
                  </button>
                </div>
              </motion.div>
            )}
          </AnimatePresence>
        </div>
      </div>
    </div>
  );
}
