import { Link } from 'react-router-dom'
import { Button } from '@/components/ui/button'
import { 
  BookOpen, 
  Users, 
  Award, 
  Sparkles, 
  ArrowRight,
  Play,
  Star,
  Globe,
  Zap
} from 'lucide-react'

const Home = () => {
  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="hero-gradient py-20 lg:py-32">
        <div className="container-youth">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div className="text-white space-y-8">
              <div className="space-y-4">
                <h1 className="text-responsive-xl font-bold leading-tight">
                  Empowering African Youth with 
                  <span className="block text-accent"> AI & Technology</span>
                </h1>
                <p className="text-xl lg:text-2xl text-white/90 leading-relaxed">
                  Join thousands of young Africans learning cutting-edge AI and technology skills. 
                  Build your future, one lesson at a time.
                </p>
              </div>
              
              <div className="flex flex-col sm:flex-row gap-4">
                <Link to="/register">
                  <Button className="btn-accent text-lg px-8 py-4">
                    Start Learning Free
                    <ArrowRight className="w-5 h-5 ml-2" />
                  </Button>
                </Link>
                <Button 
                  variant="outline" 
                  className="text-lg px-8 py-4 border-white/30 text-white hover:bg-white/10"
                >
                  <Play className="w-5 h-5 mr-2" />
                  Watch Demo
                </Button>
              </div>
              
              {/* Stats */}
              <div className="grid grid-cols-3 gap-6 pt-8">
                <div className="text-center">
                  <div className="text-3xl font-bold">10K+</div>
                  <div className="text-white/80">Students</div>
                </div>
                <div className="text-center">
                  <div className="text-3xl font-bold">50+</div>
                  <div className="text-white/80">Courses</div>
                </div>
                <div className="text-center">
                  <div className="text-3xl font-bold">20+</div>
                  <div className="text-white/80">Countries</div>
                </div>
              </div>
            </div>
            
            {/* Hero Image/Animation */}
            <div className="relative">
              <div className="w-full h-96 bg-white/10 rounded-3xl backdrop-blur-sm border border-white/20 flex items-center justify-center">
                <div className="text-center space-y-4">
                  <div className="w-24 h-24 bg-accent rounded-full flex items-center justify-center mx-auto animate-bounce-gentle">
                    <Sparkles className="w-12 h-12 text-accent-foreground" />
                  </div>
                  <p className="text-white/80">Interactive Learning Platform</p>
                </div>
              </div>
              
              {/* Floating Elements */}
              <div className="absolute -top-4 -right-4 w-16 h-16 bg-secondary rounded-2xl flex items-center justify-center animate-float">
                <BookOpen className="w-8 h-8 text-white" />
              </div>
              <div className="absolute -bottom-4 -left-4 w-16 h-16 bg-accent rounded-2xl flex items-center justify-center animate-float" style={{animationDelay: '1s'}}>
                <Award className="w-8 h-8 text-accent-foreground" />
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-background">
        <div className="container-youth">
          <div className="text-center space-y-4 mb-16">
            <h2 className="text-responsive-lg font-bold text-foreground">
              Why Choose AI Sprouts Africa?
            </h2>
            <p className="text-xl text-muted-foreground max-w-3xl mx-auto">
              We're dedicated to making AI and technology education accessible, 
              engaging, and relevant for African youth.
            </p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {/* Feature 1 */}
            <div className="card-youth p-8 text-center space-y-4 group hover:scale-105 transition-transform">
              <div className="w-16 h-16 bg-gradient-to-br from-primary to-secondary rounded-2xl flex items-center justify-center mx-auto">
                <Globe className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-semibold">African-Focused Content</h3>
              <p className="text-muted-foreground">
                Courses designed specifically for African contexts, challenges, and opportunities.
              </p>
            </div>
            
            {/* Feature 2 */}
            <div className="card-youth p-8 text-center space-y-4 group hover:scale-105 transition-transform">
              <div className="w-16 h-16 bg-gradient-to-br from-secondary to-accent rounded-2xl flex items-center justify-center mx-auto">
                <Users className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-semibold">Community Learning</h3>
              <p className="text-muted-foreground">
                Connect with peers, mentors, and industry experts across Africa.
              </p>
            </div>
            
            {/* Feature 3 */}
            <div className="card-youth p-8 text-center space-y-4 group hover:scale-105 transition-transform">
              <div className="w-16 h-16 bg-gradient-to-br from-accent to-primary rounded-2xl flex items-center justify-center mx-auto">
                <Zap className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-semibold">Hands-on Projects</h3>
              <p className="text-muted-foreground">
                Build real-world projects that solve African problems using AI and technology.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Popular Courses Section */}
      <section className="py-20 section-alt">
        <div className="container-youth">
          <div className="flex justify-between items-center mb-12">
            <div>
              <h2 className="text-responsive-lg font-bold text-foreground">
                Popular Courses
              </h2>
              <p className="text-muted-foreground mt-2">
                Start your journey with our most loved courses
              </p>
            </div>
            <Link to="/courses">
              <Button variant="outline" className="rounded-2xl">
                View All Courses
                <ArrowRight className="w-4 h-4 ml-2" />
              </Button>
            </Link>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {/* Course Card 1 */}
            <div className="card-youth overflow-hidden group">
              <div className="h-48 bg-gradient-to-br from-primary to-secondary"></div>
              <div className="p-6 space-y-4">
                <div className="flex items-center justify-between">
                  <span className="badge-youth">Beginner</span>
                  <div className="flex items-center space-x-1">
                    <Star className="w-4 h-4 text-accent fill-current" />
                    <span className="text-sm">4.9</span>
                  </div>
                </div>
                <h3 className="text-xl font-semibold">Introduction to AI</h3>
                <p className="text-muted-foreground">
                  Learn the fundamentals of artificial intelligence and machine learning.
                </p>
                <div className="flex items-center justify-between">
                  <span className="text-sm text-muted-foreground">12 lessons</span>
                  <span className="font-semibold text-primary">Free</span>
                </div>
              </div>
            </div>
            
            {/* Course Card 2 */}
            <div className="card-youth overflow-hidden group">
              <div className="h-48 bg-gradient-to-br from-secondary to-accent"></div>
              <div className="p-6 space-y-4">
                <div className="flex items-center justify-between">
                  <span className="badge-youth">Intermediate</span>
                  <div className="flex items-center space-x-1">
                    <Star className="w-4 h-4 text-accent fill-current" />
                    <span className="text-sm">4.8</span>
                  </div>
                </div>
                <h3 className="text-xl font-semibold">Python Programming</h3>
                <p className="text-muted-foreground">
                  Master Python programming for data science and AI applications.
                </p>
                <div className="flex items-center justify-between">
                  <span className="text-sm text-muted-foreground">20 lessons</span>
                  <span className="font-semibold text-primary">Free</span>
                </div>
              </div>
            </div>
            
            {/* Course Card 3 */}
            <div className="card-youth overflow-hidden group">
              <div className="h-48 bg-gradient-to-br from-accent to-primary"></div>
              <div className="p-6 space-y-4">
                <div className="flex items-center justify-between">
                  <span className="badge-youth">Advanced</span>
                  <div className="flex items-center space-x-1">
                    <Star className="w-4 h-4 text-accent fill-current" />
                    <span className="text-sm">4.9</span>
                  </div>
                </div>
                <h3 className="text-xl font-semibold">Web Development</h3>
                <p className="text-muted-foreground">
                  Build modern web applications using React and Node.js.
                </p>
                <div className="flex items-center justify-between">
                  <span className="text-sm text-muted-foreground">25 lessons</span>
                  <span className="font-semibold text-primary">Free</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-background">
        <div className="container-youth">
          <div className="card-youth p-12 text-center space-y-8 bg-gradient-to-r from-primary/10 to-secondary/10">
            <h2 className="text-responsive-lg font-bold text-foreground">
              Ready to Start Your AI Journey?
            </h2>
            <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
              Join thousands of African youth who are already building their future with AI and technology.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link to="/register">
                <Button className="btn-primary text-lg px-8 py-4">
                  Start Learning Today
                </Button>
              </Link>
              <Link to="/courses">
                <Button variant="outline" className="text-lg px-8 py-4 rounded-2xl">
                  Explore Courses
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  )
}

export default Home

