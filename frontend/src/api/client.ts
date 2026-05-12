/**
 * API client for frontend
 */

import axios, {
  AxiosInstance,
  AxiosError,
  InternalAxiosRequestConfig,
} from 'axios';
import { AuthTokens, ErrorResponse } from '@/types';

class APIClient {
  private client: AxiosInstance;
  private accessToken: string | null = null;

  constructor() {
    const baseURL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api';

    this.client = axios.create({
      baseURL,
      headers: {
        'Content-Type': 'application/json',
      },
      withCredentials: true,
    });

    // Request interceptor - add token
    this.client.interceptors.request.use(
      (config: InternalAxiosRequestConfig) => {
        if (this.accessToken) {
          config.headers.Authorization = `Bearer ${this.accessToken}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Response interceptor - handle 401
    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError<ErrorResponse>) => {
        if (error.response?.status === 401) {
          // Clear token and redirect to login
          this.clearAuth();
          if (typeof window !== 'undefined') {
            window.location.href = '/login';
          }
        }
        return Promise.reject(error);
      }
    );
  }

  /**
   * Set authentication token
   */
  public setToken(token: string | null) {
    this.accessToken = token;
    if (token) {
      localStorage.setItem('accessToken', token);
    } else {
      localStorage.removeItem('accessToken');
    }
  }

  /**
   * Get stored token
   */
  public getToken(): string | null {
    if (!this.accessToken && typeof window !== 'undefined') {
      this.accessToken = localStorage.getItem('accessToken');
    }
    return this.accessToken;
  }

  /**
   * Clear authentication
   */
  public clearAuth() {
    this.accessToken = null;
    localStorage.removeItem('accessToken');
    localStorage.removeItem('refreshToken');
  }

  /**
   * Auth endpoints
   */
  public auth = {
    register: (email: string, password: string, firstName?: string, lastName?: string) =>
      this.client.post('/auth/register', {
        email,
        password,
        firstName,
        lastName,
      }),

    login: (email: string, password: string) =>
      this.client.post<AuthTokens>('/auth/login', {
        email,
        password,
      }),

    refresh: (refreshToken: string) =>
      this.client.post<AuthTokens>('/auth/refresh', {
        refresh_token: refreshToken,
      }),

    getCurrentUser: () => this.client.get('/auth/me'),
  };

  /**
   * API Key endpoints
   */
  public apiKeys = {
    create: (name: string, description?: string, rateLimit?: number) =>
      this.client.post('/apikey/create', {
        name,
        description,
        rate_limit: rateLimit,
      }),

    list: () => this.client.get('/apikey/list'),

    delete: (keyId: number) => this.client.delete(`/apikey/${keyId}`),
  };

  /**
   * Health check
   */
  public health = {
    check: () => this.client.get('/health'),
  };

  /**
   * Get raw axios instance for custom requests
   */
  public getAxios() {
    return this.client;
  }
}

export const apiClient = new APIClient();
