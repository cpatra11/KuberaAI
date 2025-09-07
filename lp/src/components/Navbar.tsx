import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {  Menu, X } from 'lucide-react';

const Navbar: React.FC = () => {
  const [scrolled, setScrolled] = useState(false);
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  useEffect(() => {
    let lastScrollY = window.scrollY;
    let ticking = false;

    const handleScroll = () => {
      if (!ticking) {
        window.requestAnimationFrame(() => {
          const currentScrollY = window.scrollY;
          setScrolled(currentScrollY > 20);
          lastScrollY = currentScrollY;
          ticking = false;
        });
        ticking = true;
      }
    };

    window.addEventListener('scroll', handleScroll, { passive: true });
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <>
      <motion.nav
        initial={{ y: -20, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        transition={{ duration: 0.6, ease: "easeOut" }}
        className={`fixed top-0 left-0 right-0 z-50 transition-all duration-500 ease-in-out ${
          scrolled 
            ? 'bg-white/[0.06] backdrop-blur-md shadow-[0_4px_30px_rgba(0,0,0,0.1)] border-b border-white/[0.07] mt-2 mx-4 rounded-2xl' 
            : 'bg-transparent'
        }`}
      >
        <div className="max-w-7xl mx-auto px-6">
          <div className="flex items-center justify-between h-16">
            {/* Logo */}
            <motion.div 
              className="flex items-center space-x-3"
              whileHover={{ scale: 1.02 }}
              transition={{ type: "spring", stiffness: 300, damping: 20 }}
            >
              <div className="relative group">
                <div className="absolute -inset-1.5 bg-gradient-to-r from-indigo-500 to-teal-500 rounded-2xl blur opacity-30 group-hover:opacity-60 transition-opacity duration-500"></div>
                <img src="./Logo.png" alt="logo" className="relative w-10 h-10 text-white rounded-xl"/>
              </div>
              <span className="text-xl font-bold text-white/90 hover:text-white transition-colors duration-300">KuberaAI</span>
            </motion.div>

            {/* Right Side Buttons */}
            <div className="hidden md:flex items-center space-x-6">
              <motion.button
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
                transition={{ type: "spring", stiffness: 300, damping: 20 }}
                className="relative group px-5 py-2.5 rounded-xl"
              >
                <div className="absolute inset-0 bg-white/[0.05] rounded-xl backdrop-blur-md opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
                <span className="relative text-gray-300 group-hover:text-white transition-colors duration-300">Login</span>
              </motion.button>
              
              <motion.button
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
                transition={{ type: "spring", stiffness: 300, damping: 20 }}
                className="relative group"
              >
                <div className="absolute -inset-1 bg-gradient-to-r from-indigo-500 to-teal-500 rounded-2xl blur opacity-40 group-hover:opacity-70 transition-opacity duration-500"></div>
                <div className="relative px-6 py-2.5 bg-black/80 rounded-xl leading-none flex items-center backdrop-blur-sm">
                  <span className="bg-gradient-to-r from-indigo-400 to-teal-400 bg-clip-text text-transparent font-medium">
                    Get Started Free
                  </span>
                </div>
              </motion.button>
            </div>

            {/* Mobile Menu Button */}
            <motion.button
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
              transition={{ type: "spring", stiffness: 300, damping: 20 }}
              onClick={() => setIsMenuOpen(!isMenuOpen)}
              className="relative p-2.5 md:hidden group"
            >
              <div className="absolute inset-0 bg-white/[0.05] rounded-xl backdrop-blur-md opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
              {isMenuOpen ? (
                <X className="relative w-6 h-6 text-gray-300 group-hover:text-white transition-colors duration-300" />
              ) : (
                <Menu className="relative w-6 h-6 text-gray-300 group-hover:text-white transition-colors duration-300" />
              )}
            </motion.button>
          </div>
        </div>
      </motion.nav>

      {/* Mobile Menu */}
      <AnimatePresence>
        {isMenuOpen && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            transition={{ duration: 0.3, ease: "easeOut" }}
            className="fixed inset-x-4 top-20 z-40 md:hidden"
          >
            <div className="relative bg-white/[0.05] backdrop-blur-md rounded-2xl border border-white/[0.07] shadow-[0_4px_30px_rgba(0,0,0,0.1)] p-4">
              <div className="flex flex-col space-y-3">
                <motion.button
                  whileHover={{ scale: 1.01 }}
                  whileTap={{ scale: 0.99 }}
                  className="text-gray-300 hover:text-white transition-all duration-300 text-left px-4 py-2.5 hover:bg-white/[0.05] rounded-xl"
                >
                  Login
                </motion.button>
                <motion.button
                  whileHover={{ scale: 1.01 }}
                  whileTap={{ scale: 0.99 }}
                  className="relative group"
                >
                  <div className="absolute -inset-1 bg-gradient-to-r from-indigo-500 to-teal-500 rounded-xl blur opacity-40 group-hover:opacity-70 transition-opacity duration-500"></div>
                  <div className="relative px-4 py-2.5 bg-black/80 rounded-xl text-left backdrop-blur-sm">
                    <span className="bg-gradient-to-r from-indigo-400 to-teal-400 bg-clip-text text-transparent font-medium">
                      Get Started Free
                    </span>
                  </div>
                </motion.button>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
};

export default Navbar;