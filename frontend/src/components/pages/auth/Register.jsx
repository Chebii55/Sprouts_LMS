import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../../context/AuthContext'
import { Button } from '@/components/ui/button'

const Register = () => {
  const [formData, setFormData] = useState({
    email: '',
    username: '',
    first_name: '',
    last_name: '',
    password: '',
    confirm_password: '',
    age: '',
    country: ''
  })

  const { register } = useAuth()
  const navigate = useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault()
    // Registration logic will be implemented later
    console.log('Register form submitted:', formData)
  }

  return (
    <div className="min-h-screen bg-background flex items-center justify-center py-12 px-4">
      <div className="max-w-md w-full">
        <div className="text-center mb-8">
          <h2 className="text-3xl font-bold text-foreground">Join AI Sprouts!</h2>
          <p className="mt-2 text-muted-foreground">
            Start your AI learning journey today
          </p>
        </div>
        
        <div className="card-youth p-8">
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <input
                type="text"
                placeholder="First Name"
                className="input-youth"
                required
              />
              <input
                type="text"
                placeholder="Last Name"
                className="input-youth"
                required
              />
            </div>
            
            <input
              type="email"
              placeholder="Email Address"
              className="input-youth w-full"
              required
            />
            
            <input
              type="text"
              placeholder="Username"
              className="input-youth w-full"
              required
            />
            
            <input
              type="password"
              placeholder="Password"
              className="input-youth w-full"
              required
            />
            
            <Button type="submit" className="btn-primary w-full">
              Create Account
            </Button>
          </form>
          
          <div className="mt-6 text-center">
            <p className="text-muted-foreground">
              Already have an account?{' '}
              <Link to="/login" className="text-primary hover:underline font-medium">
                Sign in here
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Register

