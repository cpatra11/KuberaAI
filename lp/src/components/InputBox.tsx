import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Send, Upload, Globe, User, Loader } from 'lucide-react';

interface Message {
  id: string;
  type: 'user' | 'bot';
  content: string;
}

const InputBox: React.FC = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isGenerating, setIsGenerating] = useState(false);
  const [inputValue, setInputValue] = useState('');
  const [selectedActionIndex, setSelectedActionIndex] = useState<number | null>(null);

  const handleQuickActionClick = (query: string, index: number) => {
    // Set the selected index for animation
    setSelectedActionIndex(index);
    
    // Animate typing effect
    let currentLength = 0;
    const interval = setInterval(() => {
      currentLength += 1;
      setInputValue(query.slice(0, currentLength));
      
      if (currentLength >= query.length) {
        clearInterval(interval);
        // Reset selection after typing is complete
        setTimeout(() => setSelectedActionIndex(null), 500);
      }
    }, 20); // Adjust speed of typing
  };

  const handleSubmit = async () => {
    if (!inputValue.trim()) return;

    // Add user message
    const userMessage: Message = {
      id: Date.now().toString(),
      type: 'user',
      content: inputValue
    };
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');

    // Simulate bot response
    setIsGenerating(true);
    
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 2000));
    
    // Add bot response
    const botMessage: Message = {
      id: (Date.now() + 1).toString(),
      type: 'bot',
      content: 'This is a sample response. Later, this will be replaced with actual AI-generated content. For now, I\'m just showing you how the interface will look and feel.'
    };
    setMessages(prev => [...prev, botMessage]);
    setIsGenerating(false);
  };
  
  const quickActions = [
    {
      title: "Wealth Creation",
      query: 'I earn ₹50,000 per month and want to start investing for wealth creation'
    },
    {
      title: "Car Purchase",
      query: 'I save ₹5,000 a month and want to buy a ₹15,00,000 car in 4 years-is it realistic?'
    },
    {
      title: "Home Planning",
      query: 'I earn ₹40,000/month and want to buy a ₹1,00,00,000 house in 8 years'
    },
    {
      title: "Retirement",
      query: `I'm 30 years old and want ₹2,00,00,000 for retirement by age 60-help me plan`
    }
  ];

  return (
    <div className="relative z-10 max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 mt-16">
      {/* Enhanced Chat Messages */}
      <div className="mb-16 space-y-6 min-h-[120px] max-h-[400px] overflow-y-auto scrollbar-thin scrollbar-thumb-gray-600 scrollbar-track-transparent pb-6">
        <AnimatePresence>
          {messages.map((message) => (
            <motion.div
              key={message.id}
              initial={{ opacity: 0, y: 20, scale: 0.95 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              exit={{ opacity: 0, y: -20, scale: 0.95 }}
              transition={{ duration: 0.4, ease: "easeOut" }}
              className={`flex items-start ${
                message.type === 'user' ? 'flex-row-reverse space-x-reverse' : 'flex-row space-x-4'
              }`}
            >
              {/* Enhanced Avatar */}
              <motion.div 
                className={`flex-shrink-0 flex items-center justify-center w-10 h-10 rounded-2xl shadow-lg ${
                  message.type === 'user' 
                    ? 'bg-gradient-to-br from-indigo-500 to-indigo-600 shadow-indigo-500/30' 
                    : 'bg-gradient-to-br from-gray-800 to-gray-900 border border-teal-500/30 shadow-teal-500/20'
                }`}
                whileHover={{ scale: 1.1 }}
                transition={{ duration: 0.2 }}
              >
                {message.type === 'user' 
                  ? <User className="w-5 h-5 text-white" />
                  : <img src="./Logo.png" alt="KuberaAI" className="w-5 h-5 rounded-full" />
                }
              </motion.div>

              {/* Enhanced Message Content */}
              <motion.div 
                className="max-w-[75%] group"
                initial={{ scale: 0.9 }}
                animate={{ scale: 1 }}
                transition={{ duration: 0.3, delay: 0.1 }}
              >
                <div className={`relative p-5 rounded-3xl shadow-xl backdrop-blur-xl border transition-all duration-300 ${
                  message.type === 'user'
                    ? 'bg-gradient-to-br from-indigo-500/20 to-indigo-600/20 border-indigo-500/30 ml-auto shadow-indigo-500/20'
                    : 'bg-gradient-to-br from-teal-500/10 to-emerald-500/10 border-teal-500/20 shadow-teal-500/10'
                }`}>
                  {/* Message timestamp */}
                  <div className={`text-xs opacity-50 mb-2 ${
                    message.type === 'user' ? 'text-right text-indigo-200' : 'text-left text-teal-200'
                  }`}>
                    {new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                  </div>
                  
                  <p className="text-white/95 text-sm leading-relaxed">{message.content}</p>
                  
                  {/* Subtle corner accent */}
                  <div className={`absolute bottom-0 ${
                    message.type === 'user' ? 'right-0' : 'left-0'
                  } w-6 h-6 ${
                    message.type === 'user' 
                      ? 'bg-gradient-to-tl from-indigo-500/30 to-transparent' 
                      : 'bg-gradient-to-tr from-teal-500/30 to-transparent'
                  } ${
                    message.type === 'user' ? 'rounded-tl-2xl' : 'rounded-tr-2xl'
                  }`} />
                </div>
                
                {/* Message actions on hover */}
                <motion.div
                  className="flex items-center justify-center space-x-2 mt-2 opacity-0 group-hover:opacity-100 transition-opacity duration-200"
                  initial={{ y: 10 }}
                  animate={{ y: 0 }}
                >
                  <button className="text-xs text-gray-500 hover:text-gray-300 transition-colors">
                    Copy
                  </button>
                  <span className="text-gray-600">•</span>
                  <button className="text-xs text-gray-500 hover:text-gray-300 transition-colors">
                    Share
                  </button>
                </motion.div>
              </motion.div>
            </motion.div>
          ))}
          
          {/* Enhanced Loading Message */}
          {isGenerating && (
            <motion.div
              initial={{ opacity: 0, y: 20, scale: 0.95 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              exit={{ opacity: 0, y: -20, scale: 0.95 }}
              className="flex items-start space-x-4 flex-row"
            >
              <motion.div 
                className="flex-shrink-0 flex items-center justify-center w-10 h-10 bg-gradient-to-br from-gray-800 to-gray-900 border border-teal-500/30 rounded-2xl shadow-lg shadow-teal-500/20"
                animate={{ 
                  boxShadow: [
                    "0 0 20px rgba(20, 184, 166, 0.2)",
                    "0 0 30px rgba(20, 184, 166, 0.4)", 
                    "0 0 20px rgba(20, 184, 166, 0.2)"
                  ]
                }}
                transition={{ duration: 2, repeat: Infinity }}
              >
                <img src="./Logo.png" alt="KuberaAI" className="w-5 h-5 rounded-full" />
              </motion.div>
              
              <div className="max-w-[75%]">
                <div className="relative p-5 rounded-3xl bg-gradient-to-br from-teal-500/10 to-emerald-500/10 backdrop-blur-xl border border-teal-500/20 shadow-xl shadow-teal-500/10">
                  <div className="flex items-center space-x-3">
                    <motion.div
                      animate={{ rotate: 360 }}
                      transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
                      className="relative"
                    >
                      <Loader className="w-5 h-5 text-teal-400" />
                    </motion.div>
                    
                    <div className="flex flex-col">
                      <p className="text-white/95 text-sm">Analyzing your query...</p>
                      <div className="flex space-x-1 mt-2">
                        {[0, 1, 2].map((i) => (
                          <motion.div
                            key={i}
                            className="w-2 h-2 bg-teal-400 rounded-full"
                            animate={{ 
                              scale: [1, 1.2, 1],
                              opacity: [0.5, 1, 0.5]
                            }}
                            transition={{
                              duration: 1.5,
                              repeat: Infinity,
                              delay: i * 0.2,
                            }}
                          />
                        ))}
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>

      {/* Enhanced Input Box with Morphism */}
      <motion.div
        initial={{ y: 40, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        transition={{ duration: 0.8, delay: 0.8 }}
        className="relative group mt-8"
      >
        {/* Glowing border effect */}
        <div className="absolute -inset-1 bg-gradient-to-r from-indigo-500 via-purple-500 to-teal-500 rounded-3xl blur opacity-20 group-hover:opacity-40 transition duration-500" />
        
        <div className="relative bg-black/40 backdrop-blur-2xl border border-white/10 rounded-3xl p-8 shadow-2xl">
          <div className="flex items-center space-x-6">
            {/* Enhanced Globe Icon */}
            <motion.div 
              className="flex items-center justify-center w-12 h-12 bg-gradient-to-br from-indigo-500/20 to-teal-500/20 border border-indigo-500/30 rounded-2xl"
              whileHover={{ scale: 1.1, rotate: 360 }}
              transition={{ duration: 0.6 }}
            >
              <Globe className="w-6 h-6 text-indigo-400" />
            </motion.div>
            
            <div className="flex-1 relative">
              <input
                type="text"
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                onKeyPress={(e) => {
                  if (e.key === 'Enter' && !e.shiftKey) {
                    e.preventDefault();
                    handleSubmit();
                  }
                }}
                placeholder="Ask about your portfolio performance, investment strategies, or financial goals..."
                className={`w-full bg-transparent text-white placeholder-gray-400 text-xl focus:outline-none transition-all duration-300 py-2
                  ${inputValue ? 'placeholder-transparent' : 'placeholder-gray-400'}`}
              />
              {/* Enhanced animated underline with gradient */}
              <motion.div 
                className="absolute bottom-0 left-0 h-0.5 w-full bg-gradient-to-r from-indigo-500 via-purple-500 to-teal-500 transform origin-left rounded-full"
                initial={{ scaleX: 0 }}
                animate={{ scaleX: inputValue ? 1 : 0 }}
                transition={{ duration: 0.3 }}
              />
              
              {/* Typing indicator */}
              {inputValue && (
                <motion.div
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  className="absolute -bottom-8 left-0 text-xs text-gray-500"
                >
                  Press Enter to send
                </motion.div>
              )}
            </div>

            <div className="flex items-center space-x-3">
              {/* Enhanced Upload Button */}
              <motion.button
                whileHover={{ scale: 1.1, y: -2 }}
                whileTap={{ scale: 0.9 }}
                className="relative group flex items-center justify-center w-12 h-12 bg-white/5 hover:bg-white/10 border border-white/10 hover:border-white/20 rounded-2xl transition-all duration-300"
              >
                <div className="absolute inset-0 bg-gradient-to-br from-indigo-500/10 to-teal-500/10 rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
                <Upload className="w-5 h-5 text-gray-400 group-hover:text-white transition-colors duration-300" />
              </motion.button>
              
              {/* Enhanced Send Button */}
              <motion.button
                whileHover={{ 
                  scale: 1.1, 
                  y: -2,
                  boxShadow: "0 10px 30px rgba(99, 102, 241, 0.4)",
                }}
                whileTap={{ scale: 0.9 }}
                onClick={handleSubmit}
                className={`relative overflow-hidden flex items-center justify-center w-12 h-12 rounded-2xl transition-all duration-300 ${
                  isGenerating
                    ? 'bg-gray-700/50 cursor-not-allowed border border-gray-600/50'
                    : 'bg-gradient-to-r from-indigo-500 to-teal-500 hover:from-indigo-400 hover:to-teal-400 shadow-lg'
                }`}
                disabled={isGenerating}
              >
                {isGenerating ? (
                  <motion.div
                    animate={{ rotate: 360 }}
                    transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
                    className="relative z-10"
                  >
                    <Loader className="w-5 h-5 text-gray-400" />
                  </motion.div>
                ) : (
                  <motion.div
                    whileHover={{ x: 2 }}
                    className="relative z-10"
                  >
                    <Send className="w-5 h-5 text-white" />
                  </motion.div>
                )}
                
                {/* Shimmer effect */}
                {!isGenerating && (
                  <motion.div
                    className="absolute inset-0 bg-gradient-to-r from-transparent via-white/20 to-transparent"
                    initial={{ x: "-100%" }}
                    whileHover={{ x: "100%" }}
                    transition={{ duration: 0.6 }}
                  />
                )}
              </motion.button>
            </div>
          </div>
        </div>
      </motion.div>

      {/* Enhanced Quick Action Cards */}
      <motion.div
        initial={{ y: 20, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        transition={{ duration: 0.6, delay: 1.0 }}
        className="grid grid-cols-1 sm:grid-cols-2 gap-6 mt-16"
      >
        {quickActions.map((action, index) => (
          <motion.button
            key={index}
            whileHover={{ 
              scale: 1.03,
              y: -5,
              transition: { duration: 0.2, ease: "easeOut" }
            }}
            whileTap={{ scale: 0.98 }}
            initial={{ y: 30, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ 
              duration: 0.6, 
              delay: 1.2 + index * 0.15,
              ease: "easeOut"
            }}
            onClick={() => handleQuickActionClick(action.query, index)}
            className="group relative text-left cursor-pointer"
          >
            {/* Enhanced Gradient Border Effect */}
            <div 
              className={`absolute -inset-1 bg-gradient-to-r from-indigo-500 via-purple-500 to-teal-500 rounded-2xl blur transition-all duration-500
                ${selectedActionIndex === index ? 'opacity-60 blur-md' : 'opacity-10 group-hover:opacity-30'}`}
            />
            
            {/* Card Content */}
            <div 
              className={`relative backdrop-blur-2xl border rounded-2xl p-6 transition-all duration-300 overflow-hidden
                ${selectedActionIndex === index 
                  ? 'bg-white/[0.08] border-white/[0.2] shadow-2xl' 
                  : 'bg-white/[0.02] hover:bg-white/[0.06] border-white/[0.05] hover:border-white/[0.1]'
                }`}
            >
              {/* Floating icon indicator */}
              <motion.div
                className="absolute top-4 right-4 w-2 h-2 bg-gradient-to-r from-indigo-400 to-teal-400 rounded-full"
                animate={{
                  scale: [1, 1.2, 1],
                  opacity: [0.5, 1, 0.5],
                }}
                transition={{
                  duration: 2,
                  repeat: Infinity,
                  ease: "easeInOut",
                }}
              />
              
              {/* Enhanced Title with icon */}
              <div className="flex items-center space-x-2 mb-3">
                <div className="w-6 h-6 bg-gradient-to-br from-indigo-500 to-teal-500 rounded-lg flex items-center justify-center">
                  <div className="w-2 h-2 bg-white rounded-full" />
                </div>
                <h3 className="text-sm font-semibold bg-gradient-to-r from-indigo-400 to-teal-400 bg-clip-text text-transparent">
                  {action.title}
                </h3>
              </div>
              
              {/* Enhanced Query text */}
              <p className={`text-sm leading-relaxed transition-all duration-300
                ${selectedActionIndex === index ? 'text-white' : 'text-gray-300 group-hover:text-gray-200'}`}
              >
                {action.query}
              </p>
              
              {/* Interactive corner accent */}
              <motion.div
                className="absolute bottom-0 right-0 w-8 h-8 bg-gradient-to-tl from-indigo-500/20 to-transparent rounded-tl-2xl"
                initial={{ scale: 0, opacity: 0 }}
                whileHover={{ scale: 1, opacity: 1 }}
                transition={{ duration: 0.2 }}
              />
              
              {/* Shimmer effect on hover */}
              <motion.div
                className="absolute inset-0 bg-gradient-to-r from-transparent via-white/5 to-transparent opacity-0 group-hover:opacity-100"
                initial={{ x: "-100%" }}
                whileHover={{ x: "100%" }}
                transition={{ duration: 0.8 }}
              />
            </div>
          </motion.button>
        ))}
      </motion.div>
    </div>
  );
};

export default InputBox;