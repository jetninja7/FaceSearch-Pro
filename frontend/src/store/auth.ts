/**
 * Authentication store using Zustand
 */

import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { User, AuthTokens } from '@/types';
import { apiClient } from '@/api/client';

interface AuthState {
  user: User | null;
  token: string | null;
  isLoading: boolean;
  error: string | null;
  isAuthenticated: boolean;

  // Actions
  register: (email: string, password: string, firstName?: string, lastName?: string) => Promise<void>;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  setToken: (token: string | null) => void;
  getCurrentUser: () => Promise<void>;
  clearError: () => void;
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set, get) => ({
      user: null,
      token: null,
      isLoading: false,
      error: null,
      isAuthenticated: false,

      register: async (email, password, firstName, lastName) => {
        set({ isLoading: true, error: null });
        try {
          const response = await apiClient.auth.register(email, password, firstName, lastName);
          set({
            user: response.data,
            isAuthenticated: true,
            isLoading: false,
          });
        } catch (error: any) {
          const errorMessage = error.response?.data?.message || 'Registration failed';
          set({
            error: errorMessage,
            isLoading: false,
          });
          throw error;
        }
      },

      login: async (email, password) => {
        set({ isLoading: true, error: null });
        try {
          const response = await apiClient.auth.login(email, password);
          const { access_token, refresh_token } = response.data;

          apiClient.setToken(access_token);
          set({
            token: access_token,
            isAuthenticated: true,
            isLoading: false,
          });

          // Store refresh token
          if (refresh_token) {
            localStorage.setItem('refreshToken', refresh_token);
          }

          // Get user info
          const userResponse = await apiClient.auth.getCurrentUser();
          set({ user: userResponse.data });
        } catch (error: any) {
          const errorMessage = error.response?.data?.message || 'Login failed';
          set({
            error: errorMessage,
            isLoading: false,
          });
          throw error;
        }
      },

      logout: () => {
        apiClient.clearAuth();
        set({
          user: null,
          token: null,
          isAuthenticated: false,
        });
      },

      setToken: (token) => {
        apiClient.setToken(token);
        set({ token });
      },

      getCurrentUser: async () => {
        set({ isLoading: true });
        try {
          const response = await apiClient.auth.getCurrentUser();
          set({
            user: response.data,
            isAuthenticated: true,
            isLoading: false,
          });
        } catch (error) {
          set({
            isAuthenticated: false,
            isLoading: false,
          });
          apiClient.clearAuth();
        }
      },

      clearError: () => set({ error: null }),
    }),
    {
      name: 'auth-storage',
      partialize: (state) => ({
        token: state.token,
        user: state.user,
        isAuthenticated: state.isAuthenticated,
      }),
    }
  )
);
