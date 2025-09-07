import React, { useRef, useMemo, useState } from 'react';
import { Canvas, useFrame, useThree } from '@react-three/fiber';
import { 
  Sphere, 
  Box, 
  Torus, 
  MeshDistortMaterial, 
  Float, 
  Environment,
  Sparkles,
  OrbitControls,
  Stars,
  Cloud
} from '@react-three/drei';
import * as THREE from 'three';

// Enhanced floating geometry with distortion effects
function EnhancedGeometry({ 
  position, 
  geometry, 
  color, 
  speed = 1 
}: { 
  position: [number, number, number], 
  geometry: 'sphere' | 'box' | 'torus',
  color: string,
  speed?: number
}) {
  const meshRef = useRef<THREE.Mesh>(null);
  const [hovered, setHovered] = useState(false);
  
  useFrame((state) => {
    if (meshRef.current) {
      meshRef.current.rotation.x = state.clock.elapsedTime * 0.2 * speed;
      meshRef.current.rotation.y = state.clock.elapsedTime * 0.3 * speed;
      meshRef.current.position.y = position[1] + Math.sin(state.clock.elapsedTime * speed) * 0.3;
      
      // Interactive scaling
      const targetScale = hovered ? 1.2 : 1;
      meshRef.current.scale.lerp(new THREE.Vector3(targetScale, targetScale, targetScale), 0.1);
    }
  });

  return (
    <Float speed={speed} rotationIntensity={1} floatIntensity={2}>
      {geometry === 'sphere' && (
        <Sphere
          ref={meshRef}
          position={position}
          args={[0.8]}
          onPointerOver={() => setHovered(true)}
          onPointerOut={() => setHovered(false)}
        >
          <MeshDistortMaterial
            color={color}
            transparent
            opacity={0.7}
            roughness={0}
            metalness={0.8}
            distort={hovered ? 0.6 : 0.3}
            speed={2}
          />
        </Sphere>
      )}
      {geometry === 'box' && (
        <Box
          ref={meshRef}
          position={position}
          args={[0.8, 0.8, 0.8]}
          onPointerOver={() => setHovered(true)}
          onPointerOut={() => setHovered(false)}
        >
          <MeshDistortMaterial
            color={color}
            transparent
            opacity={0.7}
            roughness={0}
            metalness={0.8}
            distort={hovered ? 0.6 : 0.3}
            speed={2}
          />
        </Box>
      )}
      {geometry === 'torus' && (
        <Torus
          ref={meshRef}
          position={position}
          args={[0.6, 0.25, 16, 32]}
          onPointerOver={() => setHovered(true)}
          onPointerOut={() => setHovered(false)}
        >
          <MeshDistortMaterial
            color={color}
            transparent
            opacity={0.7}
            roughness={0}
            metalness={0.8}
            distort={hovered ? 0.6 : 0.3}
            speed={2}
          />
        </Torus>
      )}
    </Float>
  );
}

// Advanced particle system with interactive behavior
function AdvancedParticles({ count = 200 }: { count?: number }) {
  const meshRef = useRef<THREE.InstancedMesh>(null);
  const { mouse, viewport } = useThree();
  
  const particles = useMemo(() => {
    const temp = [];
    for (let i = 0; i < count; i++) {
      temp.push({
        position: [
          (Math.random() - 0.5) * 30,
          (Math.random() - 0.5) * 30,
          (Math.random() - 0.5) * 30,
        ],
        rotation: [Math.random() * Math.PI, Math.random() * Math.PI, Math.random() * Math.PI],
        scale: Math.random() * 0.3 + 0.1,
        speed: Math.random() * 0.02 + 0.01,
      });
    }
    return temp;
  }, [count]);

  useFrame((state) => {
    if (meshRef.current) {
      particles.forEach((particle, index) => {
        const matrix = new THREE.Matrix4();
        
        // Mouse interaction
        const mouseInfluence = new THREE.Vector3(
          mouse.x * viewport.width * 0.1,
          mouse.y * viewport.height * 0.1,
          0
        );
        
        matrix.makeTranslation(
          particle.position[0] + Math.sin(state.clock.elapsedTime * particle.speed + index) * 0.5 + mouseInfluence.x * 0.1,
          particle.position[1] + Math.cos(state.clock.elapsedTime * particle.speed + index) * 0.5 + mouseInfluence.y * 0.1,
          particle.position[2] + Math.sin(state.clock.elapsedTime * particle.speed) * 0.3
        );
        
        matrix.scale(new THREE.Vector3(particle.scale, particle.scale, particle.scale));
        meshRef.current!.setMatrixAt(index, matrix);
      });
      meshRef.current.instanceMatrix.needsUpdate = true;
    }
  });

  return (
    <instancedMesh ref={meshRef} args={[undefined, undefined, count]}>
      <sphereGeometry args={[0.02]} />
      <meshStandardMaterial 
        color="#6366f1" 
        transparent 
        opacity={0.8}
        emissive="#6366f1"
        emissiveIntensity={0.2}
      />
    </instancedMesh>
  );
}

// Animated background waves
function BackgroundWaves() {
  const meshRef = useRef<THREE.Mesh<THREE.PlaneGeometry, THREE.ShaderMaterial>>(null);
  
  useFrame((state) => {
    if (meshRef.current) {
      meshRef.current.rotation.z = state.clock.elapsedTime * 0.1;
      meshRef.current.material.uniforms.uTime.value = state.clock.elapsedTime;
    }
  });

  const shaderMaterial = useMemo(() => {
    return new THREE.ShaderMaterial({
      uniforms: {
        uTime: { value: 0 },
        uResolution: { value: new THREE.Vector2(window.innerWidth, window.innerHeight) }
      },
      vertexShader: `
        uniform float uTime;
        varying vec2 vUv;
        varying vec3 vPosition;
        
        void main() {
          vUv = uv;
          vPosition = position;
          
          vec3 pos = position;
          pos.z += sin(pos.x * 0.1 + uTime) * 0.5;
          pos.z += cos(pos.y * 0.1 + uTime) * 0.5;
          
          gl_Position = projectionMatrix * modelViewMatrix * vec4(pos, 1.0);
        }
      `,
      fragmentShader: `
        uniform float uTime;
        varying vec2 vUv;
        varying vec3 vPosition;
        
        void main() {
          vec2 center = vec2(0.5, 0.5);
          float dist = distance(vUv, center);
          
          float wave = sin(dist * 10.0 - uTime * 2.0) * 0.5 + 0.5;
          vec3 color = mix(vec3(0.2, 0.1, 0.4), vec3(0.1, 0.4, 0.6), wave);
          
          gl_FragColor = vec4(color, 0.1);
        }
      `,
      transparent: true,
      side: THREE.DoubleSide,
    });
  }, []);

  return (
    <mesh ref={meshRef} position={[0, 0, -10]} scale={[20, 20, 1]}>
      <planeGeometry args={[1, 1, 32, 32]} />
      <primitive object={shaderMaterial} />
    </mesh>
  );
}

// Interactive floating text alternative
function InteractiveText() {
  const [hovered, setHovered] = useState(false);
  
  return (
    <Float speed={1.5} rotationIntensity={0.3} floatIntensity={1}>
      <mesh
        position={[0, 2, -5]}
        onPointerOver={() => setHovered(true)}
        onPointerOut={() => setHovered(false)}
      >
        <boxGeometry args={[3, 0.5, 0.1]} />
        <MeshDistortMaterial
          color={hovered ? "#14b8a6" : "#6366f1"}
          transparent
          opacity={0.8}
          distort={hovered ? 0.4 : 0.1}
          speed={3}
        />
      </mesh>
    </Float>
  );
}

// Main Enhanced 3D Background Component
const ThreeBackground: React.FC = () => {
  return (
    <div className="fixed inset-0 w-full h-full pointer-events-none z-0">
      <Canvas
        camera={{ position: [0, 0, 15], fov: 60 }}
        style={{ background: 'transparent' }}
        gl={{ alpha: true, antialias: true }}
        dpr={[1, 2]}
      >
        {/* Enhanced Lighting */}
        <ambientLight intensity={0.3} />
        <directionalLight position={[10, 10, 10]} intensity={0.8} color="#6366f1" />
        <directionalLight position={[-10, -10, -10]} intensity={0.6} color="#14b8a6" />
        <pointLight position={[0, 0, 5]} intensity={1} color="#8b5cf6" />
        
        {/* Environment for reflections */}
        <Environment preset="night" />
        
        {/* Animated background waves */}
        <BackgroundWaves />
        
        {/* Enhanced floating geometries */}
        <EnhancedGeometry 
          position={[-4, 3, -2]} 
          geometry="sphere" 
          color="#6366f1" 
          speed={0.8}
        />
        <EnhancedGeometry 
          position={[4, -2, -3]} 
          geometry="box" 
          color="#14b8a6" 
          speed={1.2}
        />
        <EnhancedGeometry 
          position={[0, 0, -4]} 
          geometry="torus" 
          color="#8b5cf6" 
          speed={1.0}
        />
        <EnhancedGeometry 
          position={[-2, -3, -1]} 
          geometry="sphere" 
          color="#f59e0b" 
          speed={0.6}
        />
        <EnhancedGeometry 
          position={[3, 3, -2]} 
          geometry="box" 
          color="#ef4444" 
          speed={1.4}
        />
        
        {/* Interactive 3D Text */}
        <InteractiveText />
        
        {/* Advanced particle system */}
        <AdvancedParticles count={150} />
        
        {/* Sparkles for extra magic */}
        <Sparkles
          count={100}
          scale={[20, 20, 20]}
          size={2}
          speed={0.3}
          opacity={0.6}
          color="#6366f1"
        />
        
        {/* Floating clouds */}
        <Cloud
          position={[-8, 2, -8]}
          speed={0.2}
          opacity={0.1}
          color="#6366f1"
        />
        <Cloud
          position={[8, -2, -8]}
          speed={0.3}
          opacity={0.1}
          color="#14b8a6"
        />
        
        {/* Stars in the background */}
        <Stars
          radius={50}
          depth={50}
          count={1000}
          factor={4}
          saturation={0}
          fade
          speed={0.5}
        />
        
        {/* Subtle orbital controls for development (removed in production) */}
        {process.env.NODE_ENV === 'development' && (
          <OrbitControls enableZoom={false} enablePan={false} enableRotate={false} />
        )}
      </Canvas>
    </div>
  );
};

export default ThreeBackground;
