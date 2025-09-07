import Navbar from './components/Navbar';
import Hero from './components/Hero';
import InputBox from './components/InputBox';
import Footer from './components/Footer';
import ParticleBackground from './components/ParticleBackground';
import ThreeBackground from './components/ThreeBackground';

function App() {
  return (
    <div className="relative min-h-screen bg-black text-white overflow-x-hidden">
      {/* Enhanced Multi-layer Background */}
      <div className="fixed inset-0 w-full h-screen pointer-events-none">
        {/* Base gradient */}
        <div className="absolute inset-0 bg-gradient-to-br from-gray-900 via-slate-900 to-black" />
        
        {/* Animated gradient overlay */}
        <div className="absolute inset-0 bg-gradient-to-r from-indigo-900/20 via-purple-900/20 to-teal-900/20 animate-pulse" 
             style={{ animationDuration: '8s' }} />
        
        {/* Radial glow effects */}
        <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-indigo-500/10 rounded-full blur-3xl animate-pulse" 
             style={{ animationDuration: '6s', animationDelay: '2s' }} />
        <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-teal-500/10 rounded-full blur-3xl animate-pulse" 
             style={{ animationDuration: '7s', animationDelay: '1s' }} />
        
        {/* Mesh gradient overlay */}
        <div className="absolute inset-0 bg-[radial-gradient(ellipse_80%_50%_at_50%_-20%,rgba(120,119,198,0.2),transparent)] opacity-60" />
        <div className="absolute inset-0 bg-[conic-gradient(from_230.29deg_at_51.63%_52.16%,rgb(36_0_255_/_0.04)_0deg,rgb(0_135_255_/_0.1)_67.5deg,rgb(108_39_157_/_0.1)_198.75deg,rgb(24_38_163_/_0.04)_251.25deg,rgb(54_103_196_/_0.04)_301.88deg,rgb(105_30_255_/_0.04)_360deg)] opacity-80" />
      </div>
      
      {/* Particle System */}
      <ParticleBackground />
      
      {/* Three.js 3D Background */}
      <ThreeBackground />
      
      {/* Navbar */}
      <Navbar />

      {/* Main Content */}
      <main className="relative min-h-screen">
        {/* Hero Section */}
        <Hero />

        {/* Input Section */}
        <InputBox />

        {/* Footer */}
        <Footer />
      </main>
    </div>
  );
}

export default App;