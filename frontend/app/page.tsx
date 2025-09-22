import Link from 'next/link'
import { getServerSession } from 'next-auth'
import { redirect } from 'next/navigation'
import { authOptions } from './api/auth/[...nextauth]/authOptions'

export default async function HomePage() {
    const session = await getServerSession(authOptions)

    if (session) {
        redirect('/dashboard')
    }

    return (
        <div className="min-h-screen bg-gradient-to-br from-primary-50 to-secondary-50">
            <div className="container mx-auto px-4 py-16">
                <div className="text-center">
                    <h1 className="text-5xl font-bold text-gray-900 mb-6">
                        AI-Powered Job Search
                    </h1>
                    <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
                        Find your dream job with intelligent matching, automated applications,
                        and personalized recommendations powered by artificial intelligence.
                    </p>

                    <div className="flex flex-col sm:flex-row gap-4 justify-center">
                        <Link
                            href="/auth/signin"
                            className="btn btn-primary text-lg px-8 py-3"
                        >
                            Get Started
                        </Link>
                        <Link
                            href="/auth/signup"
                            className="btn btn-secondary text-lg px-8 py-3"
                        >
                            Sign Up
                        </Link>
                    </div>
                </div>

                <div className="mt-20 grid md:grid-cols-3 gap-8">
                    <div className="card text-center">
                        <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                            <svg className="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                            </svg>
                        </div>
                        <h3 className="text-xl font-semibold mb-2">Smart Resume Parsing</h3>
                        <p className="text-gray-600">
                            Upload your resume and let AI extract your skills, experience, and preferences automatically.
                        </p>
                    </div>

                    <div className="card text-center">
                        <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                            <svg className="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                            </svg>
                        </div>
                        <h3 className="text-xl font-semibold mb-2">Intelligent Job Matching</h3>
                        <p className="text-gray-600">
                            Get personalized job recommendations based on your profile and preferences.
                        </p>
                    </div>

                    <div className="card text-center">
                        <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                            <svg className="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                            </svg>
                        </div>
                        <h3 className="text-xl font-semibold mb-2">Automated Applications</h3>
                        <p className="text-gray-600">
                            Apply to multiple jobs automatically with our intelligent application system.
                        </p>
                    </div>
                </div>

                <div className="mt-20 text-center">
                    <h2 className="text-3xl font-bold text-gray-900 mb-8">
                        How It Works
                    </h2>
                    <div className="grid md:grid-cols-4 gap-8">
                        <div className="text-center">
                            <div className="w-12 h-12 bg-primary-600 text-white rounded-full flex items-center justify-center mx-auto mb-4 text-xl font-bold">
                                1
                            </div>
                            <h3 className="font-semibold mb-2">Upload Resume</h3>
                            <p className="text-sm text-gray-600">Upload your resume and let AI parse your skills and experience.</p>
                        </div>
                        <div className="text-center">
                            <div className="w-12 h-12 bg-primary-600 text-white rounded-full flex items-center justify-center mx-auto mb-4 text-xl font-bold">
                                2
                            </div>
                            <h3 className="font-semibold mb-2">Set Preferences</h3>
                            <p className="text-sm text-gray-600">Configure your job preferences, location, and salary expectations.</p>
                        </div>
                        <div className="text-center">
                            <div className="w-12 h-12 bg-primary-600 text-white rounded-full flex items-center justify-center mx-auto mb-4 text-xl font-bold">
                                3
                            </div>
                            <h3 className="font-semibold mb-2">Get Matches</h3>
                            <p className="text-sm text-gray-600">Receive personalized job recommendations that match your profile.</p>
                        </div>
                        <div className="text-center">
                            <div className="w-12 h-12 bg-primary-600 text-white rounded-full flex items-center justify-center mx-auto mb-4 text-xl font-bold">
                                4
                            </div>
                            <h3 className="font-semibold mb-2">Apply Automatically</h3>
                            <p className="text-sm text-gray-600">Enable auto-apply to submit applications automatically.</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    )
}
