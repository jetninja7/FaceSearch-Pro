/**
 * Frontend TypeScript types
 */

export interface User {
  id: number;
  uuid: string;
  email: string;
  firstName?: string;
  lastName?: string;
  avatar?: string;
  isActive: boolean;
  isVerified: boolean;
  isAdmin: boolean;
  themePreference: 'light' | 'dark' | 'system';
  language: string;
  createdAt: string;
  updatedAt: string;
  lastLoginAt?: string;
}

export interface AuthTokens {
  accessToken: string;
  refreshToken?: string;
  tokenType: string;
  expiresIn: number;
}

export interface APIKey {
  id: number;
  name: string;
  description?: string;
  isActive: boolean;
  rateLimit: number;
  lastUsedAt?: string;
  createdAt: string;
  expiresAt?: string;
  key?: string; // Only on creation
}

export interface Subscription {
  id: number;
  tier: 'free' | 'professional' | 'enterprise';
  status: 'active' | 'canceled' | 'expired' | 'past_due';
  currentPeriodStart?: string;
  currentPeriodEnd?: string;
  monthlySearchesUsed: number;
  monthlyIndexesUsed: number;
  createdAt: string;
  updatedAt: string;
}

export interface SearchResult {
  faceId: number;
  imageId: number;
  imageUrl: string;
  similarityScore: number;
  confidence: number;
  boundingBox: {
    x: number;
    y: number;
    width: number;
    height: number;
  };
}

export interface SearchResponse {
  id: number;
  uuid: string;
  indexName: string;
  resultsCount: number;
  faceMatchCount: number;
  results: SearchResult[];
  createdAt: string;
}

export interface UploadProgress {
  loaded: number;
  total: number;
  percentage: number;
}

export interface ErrorResponse {
  error: string;
  message: string;
  details?: Array<{
    field: string;
    message: string;
  }>;
  requestId?: string;
}
