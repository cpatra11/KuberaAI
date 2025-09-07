import React, { useEffect, useRef } from 'react';
import { motion } from 'framer-motion';
import { Sparkles, TrendingUp, BarChart3, Zap } from 'lucide-react';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { useInView } from 'react-intersection-observer';

// Register GSAP plugins
gsap.registerPlugin(ScrollTrigger);

const Hero: React.FC = () => {
  const heroRef = useRef(null);
  const headingRef = useRef(null);
  const gradientRef = useRef(null);
  const { ref: statsRef, inView: statsInView } = useInView({
    threshold: 0.3,
    triggerOnce: true,
  });

  const stats = [
    { icon: TrendingUp, value: "₹10L+", label: "Portfolio Tracked" },
    { icon: BarChart3, value: "15K+", label: "Active Users" },
    { icon: Zap, value: "99.9%", label: "Uptime" },
  ];

  useEffect(() => {
    // Initial animation timeline
    const tl = gsap.timeline({
      defaults: { ease: "power3.out" }
    });

    // Main animation sequence
    tl.fromTo(gradientRef.current,
      { opacity: 0, scale: 1.1 },
      { opacity: 1, scale: 1, duration: 1.5 }
    )
    .fromTo(headingRef.current,
      {
        opacity: 0,
        y: 50,
        rotateX: -20
      },
      {
        opacity: 1,
        y: 0,
        rotateX: 0,
        duration: 1.2,
        ease: "back.out(1.7)"
      },
      "-=1"
    );

    // Parallax effect on scroll
    gsap.to(gradientRef.current, {
      yPercent: 30,
      ease: "none",
      scrollTrigger: {
        trigger: heroRef.current,
        start: "top top",
        end: "bottom top",
        scrub: true
      }
    });

    return () => {
      // Cleanup
      tl.kill();
      ScrollTrigger.getAll().forEach(trigger => trigger.kill());
    };
  }, []);
  return (
    <div ref={heroRef} className="relative min-h-screen flex flex-col items-center justify-center px-4 sm:px-6 lg:px-8 pb-20 pt-24">
      {/* Enhanced Background Elements */}
      <div 
        ref={gradientRef}
        className="absolute inset-0 bg-gradient-to-br from-transparent via-indigo-900/20 to-teal-900/20" 
      />
      
      {/* Animated Grid Pattern */}
      <div className="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.02)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.02)_1px,transparent_1px)] bg-[size:64px_64px] opacity-40" />
      
      {/* Floating Elements */}
      <div className="absolute inset-0 overflow-hidden">
        <motion.div
          className="absolute top-1/4 left-1/4 w-3 h-3 bg-indigo-400 rounded-full opacity-60"
          animate={{
            y: [0, -20, 0],
            x: [0, 10, 0],
            scale: [1, 1.2, 1],
          }}
          transition={{
            duration: 6,
            repeat: Infinity,
            ease: "easeInOut",
          }}
        />
        <motion.div
          className="absolute top-1/3 right-1/3 w-2 h-2 bg-teal-400 rounded-full opacity-50"
          animate={{
            y: [0, 25, 0],
            x: [0, -15, 0],
            scale: [1, 0.8, 1],
          }}
          transition={{
            duration: 8,
            repeat: Infinity,
            ease: "easeInOut",
            delay: 2,
          }}
        />
        <motion.div
          className="absolute bottom-1/3 left-1/2 w-4 h-4 bg-purple-400 rounded-full opacity-40"
          animate={{
            y: [0, -30, 0],
            x: [0, 20, 0],
            scale: [1, 1.5, 1],
          }}
          transition={{
            duration: 10,
            repeat: Infinity,
            ease: "easeInOut",
            delay: 4,
          }}
        />
      </div>

      <div className="relative z-10 text-center max-w-6xl mx-auto">
        {/* Enhanced CTA Badge with Animation */}
        <motion.div
          initial={{ y: 20, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ duration: 0.6, delay: 0.2 }}
          className="mb-8"
        >
          <motion.button
            whileHover={{ 
              scale: 1.05,
              boxShadow: "0 0 30px rgba(99, 102, 241, 0.4)",
            }}
            whileTap={{ scale: 0.95 }}
            className="group relative inline-flex items-center space-x-2 bg-gradient-to-r from-indigo-600/20 to-teal-600/20 backdrop-blur-xl border border-indigo-500/30 rounded-full px-8 py-4 text-white hover:from-indigo-600/30 hover:to-teal-600/30 transition-all duration-300"
          >
            <div className="absolute inset-0 bg-gradient-to-r from-indigo-500 to-teal-500 rounded-full opacity-0 group-hover:opacity-20 transition-opacity duration-300" />
            <span className="relative z-10 font-medium">✨ AI-Powered Financial Intelligence</span>
          </motion.button>
        </motion.div>

        {/* Enhanced Main Heading with Typewriter Effect */}
        <motion.div
          ref={headingRef}
          className="mb-8"
        >
          <h1 className="text-5xl sm:text-6xl lg:text-8xl font-bold leading-tight">
            <span className="block text-white mb-4">
              Talk to Your{' '}
              <span className="relative">
                Investments
                <motion.div
                  className="absolute -bottom-2 left-0 right-0 h-1 bg-gradient-to-r from-indigo-500 to-teal-500 rounded-full"
                  initial={{ scaleX: 0 }}
                  animate={{ scaleX: 1 }}
                  transition={{ duration: 1.5, delay: 1 }}
                />
              </span>
            </span>
            <span className="block bg-gradient-to-r from-indigo-400 via-purple-400 to-teal-400 bg-clip-text text-transparent">
              Get Answers, Not Spreadsheets
            </span>
          </h1>
        </motion.div>

        {/* Enhanced Subheading */}
        <motion.p
          initial={{ y: 20, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ duration: 0.8, delay: 0.6 }}
          className="text-xl sm:text-2xl text-gray-300 mb-12 leading-relaxed max-w-4xl mx-auto font-light"
        >
          Transform your financial data into{' '}
          <span className="text-indigo-400 font-medium">actionable insights</span> with
          India's most advanced AI financial advisor. Get personalized recommendations,
          real-time analysis, and{' '}
          <span className="text-teal-400 font-medium">smart investment strategies</span>.
        </motion.p>

        {/* Stats Section */}
        <motion.div
          ref={statsRef}
          initial={{ y: 30, opacity: 0 }}
          animate={statsInView ? { y: 0, opacity: 1 } : {}}
          transition={{ duration: 0.8, delay: 0.8 }}
          className="grid grid-cols-3 gap-8 mb-12"
        >
          {stats.map((stat, index) => (
            <motion.div
              key={index}
              initial={{ y: 20, opacity: 0 }}
              animate={statsInView ? { y: 0, opacity: 1 } : {}}
              transition={{ duration: 0.6, delay: 1 + index * 0.1 }}
              className="group"
            >
              <div className="relative bg-white/[0.02] backdrop-blur-xl border border-white/[0.05] rounded-2xl p-6 hover:bg-white/[0.05] transition-all duration-300">
                <div className="absolute inset-0 bg-gradient-to-br from-indigo-500/10 to-teal-500/10 rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
                <stat.icon className="w-8 h-8 text-indigo-400 mb-3 mx-auto group-hover:scale-110 transition-transform duration-300" />
                <div className="text-2xl font-bold text-white mb-1">{stat.value}</div>
                <div className="text-sm text-gray-400">{stat.label}</div>
              </div>
            </motion.div>
          ))}
        </motion.div>

        {/* Call to Action Buttons */}
        <motion.div
          initial={{ y: 30, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ duration: 0.8, delay: 1.2 }}
          className="flex flex-col sm:flex-row items-center justify-center gap-4"
        >
          <motion.button
            whileHover={{ 
              scale: 1.05,
              boxShadow: "0 20px 40px rgba(99, 102, 241, 0.3)",
            }}
            whileTap={{ scale: 0.95 }}
            className="group relative px-8 py-4 bg-gradient-to-r from-indigo-600 to-teal-600 rounded-2xl text-white font-semibold text-lg shadow-2xl hover:from-indigo-500 hover:to-teal-500 transition-all duration-300"
          >
            <div className="absolute inset-0 bg-gradient-to-r from-indigo-400 to-teal-400 rounded-2xl opacity-0 group-hover:opacity-20 transition-opacity duration-300" />
            <span className="relative z-10">Start Your Financial Journey</span>
          </motion.button>
          
          <motion.button
            whileHover={{ 
              scale: 1.05,
              backgroundColor: "rgba(255, 255, 255, 0.1)",
            }}
            whileTap={{ scale: 0.95 }}
            className="px-8 py-4 border-2 border-white/20 rounded-2xl text-white font-semibold text-lg hover:border-white/40 transition-all duration-300"
          >
            Watch Demo
          </motion.button>
        </motion.div>
      </div>
    </div>
  );
};

export default Hero;