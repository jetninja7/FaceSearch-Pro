/**
 * Home page (landing)
 */

'use client';

import React from 'react';
import Link from 'next/link';
import { useAuthStore } from '@/store/auth';

export default function Home() {
  const { isAuthenticated } = useAuthStore();

  return (
    <main className="min-h-screen bg-gradient-to-br from-primary-50 to-secondary-50 dark:from-slate-950 dark:to-slate-900">
      {/* Header */}
      <header className="bg-white dark:bg-slate-900 border-b border-slate-200 dark:border-slate-800">
        <nav className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <div className="text-2xl font-bold text-primary-600">
            FaceSearch Pro
          </div>
          <div className="flex gap-4">
            {isAuthenticated ? (
              <>
                <Link
                  href="/dashboard"
                  className="px-4 py-2 text-sm font-medium text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 rounded-lg transition"
                >
                  Dashboard
                </Link>
                <Link
                  href="/search"
                  className="px-4 py-2 text-sm font-medium bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition"
                >
                  Search
                </Link>
              </>
            ) : (
              <>
                <Link
                  href="/login"
                  className="px-4 py-2 text-sm font-medium text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 rounded-lg transition"
                >
                  Login
                </Link>
                <Link
                  href="/signup"
                  className="px-4 py-2 text-sm font-medium bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition"
                >
                  Sign Up
                </Link>
              </>
            )}
          </div>
        </nav>
      </header>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <div className="text-center">
          <h1 className="text-5xl md:text-6xl font-bold text-slate-900 dark:text-white mb-6">
            Find Similar Faces Instantly
          </h1>
          <p className="text-xl text-slate-600 dark:text-slate-300 mb-8 max-w-2xl mx-auto">
            Powered by advanced AI technology. Search for similar faces in images with incredible accuracy and speed.
          </p>
          <div className="flex gap-4 justify-center">
            {isAuthenticated ? (
              <Link
                href="/search"
                className="px-8 py-3 bg-primary-600 text-white rounded-lg font-semibold hover:bg-primary-700 transition"
              >
                Start Searching
              </Link>
            ) : (
              <>
                <Link
                  href="/signup"
                  className="px-8 py-3 bg-primary-600 text-white rounded-lg font-semibold hover:bg-primary-700 transition"
                >
                  Get Started Free
                </Link>
                <Link
                  href="#features"
                  className="px-8 py-3 border-2 border-primary-600 text-primary-600 rounded-lg font-semibold hover:bg-primary-50 dark:hover:bg-primary-900 transition"
                >
                  Learn More
                </Link>
              </>
            )}
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <h2 className="text-3xl font-bold text-center text-slate-900 dark:text-white mb-12">
          Powerful Features
        </h2>
        <div className="grid md:grid-cols-3 gap-8">
          {[
            {
              title: 'Smart Detection',
              description: 'Advanced face detection using state-of-the-art AI models',
              icon: '🔍',
            },
            {
              title: 'Fast Search',
              description: 'Find similar faces in milliseconds using vector similarity',
              icon: '⚡',
            },
            {
              title: 'High Accuracy',
              description: 'Confidence scores and ranking for reliable results',
              icon: '🎯',
            },
            {
              title: 'Batch Processing',
              description: 'Index thousands of images efficiently',
              icon: '📦',
            },
            {
              title: 'API Access',
              description: 'Full REST API for developers with detailed documentation',
              icon: '🔌',
            },
            {
              title: 'Secure & Private',
              description: 'Enterprise-grade security with encryption',
              icon: '🔐',
            },
          ].map((feature, i) => (
            <div
              key={i}
              className="bg-white dark:bg-slate-800 p-8 rounded-lg shadow-md hover:shadow-lg transition"
            >
              <div className="text-4xl mb-4">{feature.icon}</div>
              <h3 className="text-lg font-semibold text-slate-900 dark:text-white mb-2">
                {feature.title}
              </h3>
              <p className="text-slate-600 dark:text-slate-400">
                {feature.description}
              </p>
            </div>
          ))}
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-white dark:bg-slate-900 border-t border-slate-200 dark:border-slate-800 mt-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="text-center text-slate-600 dark:text-slate-400">
            <p>&copy; 2024 FaceSearch Pro. All rights reserved.</p>
            <div className="flex gap-6 justify-center mt-4">
              <Link href="/privacy" className="hover:text-slate-900 dark:hover:text-white">
                Privacy
              </Link>
              <Link href="/terms" className="hover:text-slate-900 dark:hover:text-white">
                Terms
              </Link>
              <Link href="/docs" className="hover:text-slate-900 dark:hover:text-white">
                API Docs
              </Link>
            </div>
          </div>
        </div>
      </footer>
    </main>
  );
}
