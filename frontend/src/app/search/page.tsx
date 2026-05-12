/**
 * Search page
 */

'use client';

import React, { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuthStore } from '@/store/auth';

export default function SearchPage() {
  const router = useRouter();
  const { isAuthenticated } = useAuthStore();

  useEffect(() => {
    if (!isAuthenticated) {
      router.push('/login');
    }
  }, [isAuthenticated, router]);

  if (!isAuthenticated) {
    return null;
  }

  return (
    <main className="min-h-screen bg-slate-50 dark:bg-slate-900">
      <header className="bg-white dark:bg-slate-800 border-b border-slate-200 dark:border-slate-700">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-slate-900 dark:text-white">
            Face Search
          </h1>
        </div>
      </header>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid lg:grid-cols-3 gap-8">
          {/* Upload Section */}
          <div className="lg:col-span-1">
            <div className="bg-white dark:bg-slate-800 rounded-lg shadow p-6 sticky top-4">
              <h2 className="text-lg font-bold text-slate-900 dark:text-white mb-4">
                Upload Image
              </h2>
              <div className="border-2 border-dashed border-slate-300 dark:border-slate-600 rounded-lg p-8 text-center hover:border-primary-500 transition cursor-pointer">
                <div className="text-4xl mb-3">📸</div>
                <p className="text-slate-600 dark:text-slate-400 text-sm">
                  Drag and drop an image or click to browse
                </p>
                <p className="text-xs text-slate-500 dark:text-slate-500 mt-2">
                  JPG, PNG or WebP - Max 25MB
                </p>
              </div>

              <div className="mt-6 space-y-4">
                <div>
                  <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-2">
                    Search Index
                  </label>
                  <input
                    type="text"
                    placeholder="default"
                    className="w-full px-3 py-2 border border-slate-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-700 text-slate-900 dark:text-white"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-2">
                    Similarity Threshold
                  </label>
                  <input
                    type="range"
                    min="0"
                    max="100"
                    defaultValue="60"
                    className="w-full"
                  />
                  <p className="text-xs text-slate-500 dark:text-slate-500 mt-1">
                    60%
                  </p>
                </div>

                <button className="w-full py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition font-medium">
                  Search
                </button>
              </div>
            </div>
          </div>

          {/* Results Section */}
          <div className="lg:col-span-2">
            <div className="bg-white dark:bg-slate-800 rounded-lg shadow p-6">
              <h2 className="text-lg font-bold text-slate-900 dark:text-white mb-4">
                Results
              </h2>
              <div className="text-center py-12 text-slate-500 dark:text-slate-400">
                <p className="text-lg mb-2">📷 No image uploaded yet</p>
                <p className="text-sm">Upload an image to see similar face matches</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  );
}
