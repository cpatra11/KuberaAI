import React from 'react';
import { motion } from 'framer-motion';
import { Heart, Sparkles } from 'lucide-react';

const Footer: React.FC = () => {
  return (
    <motion.footer
      initial={{ y: 30, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.8, delay: 1.6 }}
      className="relative z-10 mt-32 pb-12"
    >
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Gradient line separator */}
        <div className="h-px w-full bg-gradient-to-r from-transparent via-white/20 to-transparent mb-12" />
        
        <div className="text-center space-y-6">
          {/* Logo and tagline */}
          <motion.div
            initial={{ y: 20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ duration: 0.6, delay: 1.8 }}
            className="flex items-center justify-center space-x-3 mb-6"
          >
            <div className="relative">
              <div className="absolute -inset-2 bg-gradient-to-r from-indigo-500 to-teal-500 rounded-full blur opacity-30" />
              <img src="./Logo.png" alt="KuberaAI" className="relative w-8 h-8 rounded-full" />
            </div>
            <h3 className="text-xl font-bold bg-gradient-to-r from-indigo-400 to-teal-400 bg-clip-text text-transparent">
              KuberaAI
            </h3>
          </motion.div>

          {/* Tagline */}
          <motion.p
            initial={{ y: 20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ duration: 0.6, delay: 2.0 }}
            className="text-gray-400 text-sm max-w-md mx-auto leading-relaxed"
          >
            Empowering your financial journey with AI-driven insights and personalized recommendations.
          </motion.p>

          {/* Copyright with love */}
          <motion.div
            initial={{ y: 20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ duration: 0.6, delay: 2.2 }}
            className="flex items-center justify-center space-x-2 text-gray-500 text-sm"
          >
            <span>© 2025 KuberaAI. Made with</span>
            <motion.div
              animate={{ 
                scale: [1, 1.2, 1],
              }}
              transition={{
                duration: 2,
                repeat: Infinity,
                ease: "easeInOut",
              }}
            >
              <Heart className="w-4 h-4 text-red-400 fill-current" />
            </motion.div>
            <span>by Noob Hackers</span>
            <Sparkles className="w-4 h-4 text-yellow-400" />
          </motion.div>

          {/* Subtle glow effect */}
          <div className="absolute bottom-0 left-1/2 transform -translate-x-1/2 w-64 h-32 bg-gradient-to-t from-indigo-500/5 to-transparent blur-3xl" />
        </div>
      </div>
    </motion.footer>
  );
};

export default Footer;