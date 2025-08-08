import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../../context/AuthContext'
import { Button } from '@/components/ui/button'
import { 
  Menu, 
  X, 
  User, 
  BookOpen, 
  Home, 
  LogOut,
  Settings,
  GraduationCap,
  Sparkles
} from 'lucide-react'

const Navbar = () => {
  const [isOpen, setIsOpen] = useState(false)
  const { user, logout, isAuthenticated } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/')
    setIsOpen(false)
  }

  const toggleMenu = () => {
    setIsOpen(!isOpen)
  }

  const closeMenu = () => {
    setIsOpen(false)
  }

  return (
    <nav className="nav-youth">
      <div className="container-youth">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <Link 
            to="/" 
            className="flex items-center space-x-2 text-2xl font-bold text-gradient"
            onClick={closeMenu}
          >
            <div className="w-10 h-10 bg-gradient-to-br from-primary to-secondary rounded-2xl flex items-center justify-center">
              <Sparkles className="w-6 h-6 text-white" />
            </div>
            <span className="hidden sm:block">AI Sprouts</span>
          </Link>

          {/* Desktop Navigation */}
          <div className="hidden md:flex items-center space-x-8">
            <Link 
              to="/" 
              className="flex items-center space-x-1 text-foreground hover:text-primary transition-colors"
            >
              <Home className="w-4 h-4" />
              <span>Home</span>
            </Link>
            <Link 
              to="/courses" 
              className="flex items-center space-x-1 text-foreground hover:text-primary transition-colors"
            >
              <BookOpen className="w-4 h-4" />
              <span>Courses</span>
            </Link>
            
            {isAuthenticated ? (
              <>
                <Link 
                  to="/dashboard" 
                  className="flex items-center space-x-1 text-foreground hover:text-primary transition-colors"
                >
                  <GraduationCap className="w-4 h-4" />
                  <span>Dashboard</span>
                </Link>
                
                {/* User Menu */}
                <div className="relative group">
                  <Button 
                    variant="ghost" 
                    className="flex items-center space-x-2 hover:bg-muted rounded-2xl"
                  >
                    <div className="w-8 h-8 bg-gradient-to-br from-primary to-secondary rounded-full flex items-center justify-center">
                      <User className="w-4 h-4 text-white" />
                    </div>
                    <span className="hidden lg:block">{user?.first_name}</span>
                  </Button>
                  
                  {/* Dropdown Menu */}
                  <div className="absolute right-0 mt-2 w-48 bg-card rounded-2xl shadow-lg border border-border opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-200 z-50">
                    <div className="p-2">
                      <Link 
                        to="/profile" 
                        className="flex items-center space-x-2 px-3 py-2 text-sm text-foreground hover:bg-muted rounded-xl transition-colors"
                      >
                        <Settings className="w-4 h-4" />
                        <span>Profile</span>
                      </Link>
                      <button 
                        onClick={handleLogout}
                        className="flex items-center space-x-2 px-3 py-2 text-sm text-foreground hover:bg-muted rounded-xl transition-colors w-full text-left"
                      >
                        <LogOut className="w-4 h-4" />
                        <span>Logout</span>
                      </button>
                    </div>
                  </div>
                </div>
              </>
            ) : (
              <div className="flex items-center space-x-4">
                <Link to="/login">
                  <Button variant="ghost" className="rounded-2xl">
                    Login
                  </Button>
                </Link>
                <Link to="/register">
                  <Button className="btn-primary">
                    Get Started
                  </Button>
                </Link>
              </div>
            )}
          </div>

          {/* Mobile menu button */}
          <div className="md:hidden">
            <Button
              variant="ghost"
              size="sm"
              onClick={toggleMenu}
              className="rounded-2xl"
            >
              {isOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
            </Button>
          </div>
        </div>

        {/* Mobile Navigation */}
        {isOpen && (
          <div className="md:hidden">
            <div className="px-2 pt-2 pb-3 space-y-1 bg-card/95 backdrop-blur-md rounded-2xl mt-2 border border-border">
              <Link 
                to="/" 
                className="flex items-center space-x-2 px-3 py-2 text-foreground hover:bg-muted rounded-xl transition-colors"
                onClick={closeMenu}
              >
                <Home className="w-4 h-4" />
                <span>Home</span>
              </Link>
              <Link 
                to="/courses" 
                className="flex items-center space-x-2 px-3 py-2 text-foreground hover:bg-muted rounded-xl transition-colors"
                onClick={closeMenu}
              >
                <BookOpen className="w-4 h-4" />
                <span>Courses</span>
              </Link>
              
              {isAuthenticated ? (
                <>
                  <Link 
                    to="/dashboard" 
                    className="flex items-center space-x-2 px-3 py-2 text-foreground hover:bg-muted rounded-xl transition-colors"
                    onClick={closeMenu}
                  >
                    <GraduationCap className="w-4 h-4" />
                    <span>Dashboard</span>
                  </Link>
                  <Link 
                    to="/profile" 
                    className="flex items-center space-x-2 px-3 py-2 text-foreground hover:bg-muted rounded-xl transition-colors"
                    onClick={closeMenu}
                  >
                    <Settings className="w-4 h-4" />
                    <span>Profile</span>
                  </Link>
                  <button 
                    onClick={handleLogout}
                    className="flex items-center space-x-2 px-3 py-2 text-foreground hover:bg-muted rounded-xl transition-colors w-full text-left"
                  >
                    <LogOut className="w-4 h-4" />
                    <span>Logout</span>
                  </button>
                </>
              ) : (
                <div className="space-y-2 pt-2">
                  <Link 
                    to="/login" 
                    className="block px-3 py-2"
                    onClick={closeMenu}
                  >
                    <Button variant="ghost" className="w-full rounded-2xl">
                      Login
                    </Button>
                  </Link>
                  <Link 
                    to="/register" 
                    className="block px-3 py-2"
                    onClick={closeMenu}
                  >
                    <Button className="btn-primary w-full">
                      Get Started
                    </Button>
                  </Link>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </nav>
  )
}

export default Navbar

