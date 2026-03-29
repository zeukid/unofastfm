import React, {createContext, useState, useEffect, useCallback} from 'react';
import {authService} from '../services/api';
export const AuthContext = createContext();
export const AuthProvider = ({children}) => {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  useEffect(() => {const checkAuth = async () => {
      try {const result = await authService.checkAuth();
        setIsAuthenticated(result.authenticated);
        setUser(result.user);} catch (error) {console.error('Error checking auth:', error);
        setIsAuthenticated(false);
        setUser(null);} finally {setLoading(false);}};checkAuth();}, []);
  const login = useCallback(async () => {try {const authUrl = await authService.login();
      window.location.href = authUrl;} catch (error) {console.error('Error logging in:', error);}}, []);
  const logout = useCallback(() => {setIsAuthenticated(false);
    setUser(null);}, []);
  const value = {isAuthenticated, user, loading, login, logout};
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;};export const useAuth = () => {
  const context = React.useContext(AuthContext);
  if (!context) throw new Error('useAuth must be used within AuthProvider');
  return context;};
