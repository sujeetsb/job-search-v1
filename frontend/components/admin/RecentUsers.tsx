'use client'

import { useState, useEffect } from 'react'
import { UserGroupIcon } from '@heroicons/react/24/outline'

interface User {
    id: string
    name: string
    email: string
    role: string
    isActive: boolean
    createdAt: string
}

export default function RecentUsers() {
    const [users, setUsers] = useState<User[]>([])
    const [loading, setLoading] = useState(true)

    useEffect(() => {
        fetchRecentUsers()
    }, [])

    const fetchRecentUsers = async () => {
        try {
            // Mock data for now - will be replaced with actual API calls
            setTimeout(() => {
                setUsers([
                    {
                        id: '1',
                        name: 'John Doe',
                        email: 'john@example.com',
                        role: 'user',
                        isActive: true,
                        createdAt: '2024-01-15'
                    },
                    {
                        id: '2',
                        name: 'Jane Smith',
                        email: 'jane@example.com',
                        role: 'user',
                        isActive: true,
                        createdAt: '2024-01-14'
                    },
                    {
                        id: '3',
                        name: 'Bob Johnson',
                        email: 'bob@example.com',
                        role: 'user',
                        isActive: false,
                        createdAt: '2024-01-13'
                    }
                ])
                setLoading(false)
            }, 1000)
        } catch (error) {
            console.error('Error fetching users:', error)
            setLoading(false)
        }
    }

    if (loading) {
        return (
            <div className="bg-white rounded-lg shadow p-6">
                <div className="animate-pulse">
                    <div className="h-6 bg-gray-200 rounded w-32 mb-4"></div>
                    {[...Array(3)].map((_, i) => (
                        <div key={i} className="flex items-center justify-between py-3 border-b border-gray-200">
                            <div className="flex items-center space-x-3">
                                <div className="w-10 h-10 bg-gray-200 rounded-full"></div>
                                <div>
                                    <div className="h-4 bg-gray-200 rounded w-24 mb-1"></div>
                                    <div className="h-3 bg-gray-200 rounded w-32"></div>
                                </div>
                            </div>
                            <div className="w-16 h-6 bg-gray-200 rounded"></div>
                        </div>
                    ))}
                </div>
            </div>
        )
    }

    return (
        <div className="bg-white rounded-lg shadow">
            <div className="px-6 py-4 border-b border-gray-200">
                <div className="flex items-center justify-between">
                    <h3 className="text-lg font-medium text-gray-900">Recent Users</h3>
                    <UserGroupIcon className="h-5 w-5 text-gray-400" />
                </div>
            </div>
            <div className="px-6 py-4">
                <div className="space-y-4">
                    {users.map((user) => (
                        <div key={user.id} className="flex items-center justify-between">
                            <div className="flex items-center space-x-3">
                                <div className="w-10 h-10 bg-primary-100 rounded-full flex items-center justify-center">
                                    <span className="text-primary-600 font-medium text-sm">
                                        {user.name.charAt(0).toUpperCase()}
                                    </span>
                                </div>
                                <div>
                                    <p className="text-sm font-medium text-gray-900">{user.name}</p>
                                    <p className="text-sm text-gray-500">{user.email}</p>
                                </div>
                            </div>
                            <div className="flex items-center space-x-2">
                                <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                                    user.isActive
                                        ? 'bg-green-100 text-green-800'
                                        : 'bg-red-100 text-red-800'
                                }`}>
                                    {user.isActive ? 'Active' : 'Inactive'}
                                </span>
                                <span className="text-xs text-gray-500 capitalize">
                                    {user.role}
                                </span>
                            </div>
                        </div>
                    ))}
                </div>
                <div className="mt-6">
                    <a
                        href="/admin/users"
                        className="text-sm text-primary-600 hover:text-primary-500 font-medium"
                    >
                        View all users →
                    </a>
                </div>
            </div>
        </div>
    )
}