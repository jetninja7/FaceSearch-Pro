/**
 * Dashboard page
 */

'use client';

import React, { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { useAuthStore } from '@/store/auth';

export default function DashboardPage() {
  const router = useRouter();
  const { user, isAuthenticated, getCurrentUser } = useAuthStore();

  useEffect(() => {
    if (!isAuthenticated) {
      router.push('/login');
    } else {
      getCurrentUser();
    }
  }, [isAuthenticated, router, getCurrentUser]);

  if (!isAuthenticated || !user) {
    return null;
  }

  return (
    <main className="min-h-screen bg-slate-50 dark:bg-slate-900">
      {/* Header */}
      <header className="bg-white dark:bg-slate-800 border-b border-slate-200 dark:border-slate-700">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-slate-900 dark:text-white">
            Dashboard
          </h1>
          <div className="flex items-center gap-4">
            <span className="text-slate-700 dark:text-slate-300">
              {user.first_name || user.email}
            </span>
            <button
              onClick={() => {
                useAuthStore.setState({ user: null, isAuthenticated: false });
                router.push('/');
              }}
              className="px-4 py-2 text-sm bg-red-600 text-white rounded-lg hover:bg-red-700 transition"
            >
              Logout
            </button>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid md:grid-cols-3 gap-6 mb-12">
          {/* Quick Actions */}
          <div className="md:col-span-2">
            <div className="bg-white dark:bg-slate-800 rounded-lg shadow p-6 mb-6">
              <h2 className="text-xl font-bold text-slate-900 dark:text-white mb-4">
                Quick Actions
              </h2>
              <div className="grid sm:grid-cols-2 gap-4">
                <Link
                  href="/search"
                  className="p-4 border-2 border-primary-500 text-primary-600 dark:text-primary-400 rounded-lg hover:bg-primary-50 dark:hover:bg-primary-900/20 transition font-medium text-center"
                >
                  🔍 Search Faces
                </Link>
                <Link
                  href="/upload"
                  className="p-4 border-2 border-secondary-500 text-secondary-600 dark:text-secondary-400 rounded-lg hover:bg-secondary-50 dark:hover:bg-secondary-900/20 transition font-medium text-center"
                >
                  📁 Upload Images
                </Link>
                <Link
                  href="/history"
                  className="p-4 border-2 border-blue-500 text-blue-600 dark:text-blue-400 rounded-lg hover:bg-blue-50 dark:hover:bg-blue-900/20 transition font-medium text-center"
                >
                  📋 Search History
                </Link>
                <Link
                  href="/api-keys"
                  className="p-4 border-2 border-green-500 text-green-600 dark:text-green-400 rounded-lg hover:bg-green-50 dark:hover:bg-green-900/20 transition font-medium text-center"
                >
                  🔑 API Keys
                </Link>
              </div>
            </div>

            {/* Recent Activity */}
            <div className="bg-white dark:bg-slate-800 rounded-lg shadow p-6">
              <h2 className="text-xl font-bold text-slate-900 dark:text-white mb-4">
                Recent Activity
              </h2>
              <p className="text-slate-600 dark:text-slate-400 text-sm">
                No recent activity yet. Start by uploading some images or performing a search.
              </p>
            </div>
          </div>

          {/* Stats */}
          <div className="bg-white dark:bg-slate-800 rounded-lg shadow p-6 h-fit">
            <h2 className="text-lg font-bold text-slate-900 dark:text-white mb-4">
              Account Stats
            </h2>
            <div className="space-y-4">
              <div>
                <p className="text-sm text-slate-600 dark:text-slate-400">Subscription Tier</p>
                <p className="text-2xl font-bold text-primary-600 capitalize">Free</p>
              </div>
              <div>
                <p className="text-sm text-slate-600 dark:text-slate-400">Searches This Month</p>
                <p className="text-2xl font-bold text-slate-900 dark:text-white">0 / 100</p>
              </div>
              <div>
                <p className="text-sm text-slate-600 dark:text-slate-400">Images Indexed</p>
                <p className="text-2xl font-bold text-slate-900 dark:text-white">0</p>
              </div>
              <Link
                href="/pricing"
                className="block text-center py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition font-medium mt-6"
              >
                Upgrade Plan
              </Link>
            </div>
          </div>
        </div>
      </div>
    </main>
  );
}
