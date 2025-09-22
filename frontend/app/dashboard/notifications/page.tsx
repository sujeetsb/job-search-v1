'use client'

import { useState } from 'react'
import { useQuery } from 'react-query'
import { formatDistanceToNow } from 'date-fns'
import {
    BellIcon,
    CheckIcon,
    TrashIcon,
    EnvelopeIcon,
    JobIcon,
    AlertIcon
} from '@heroicons/react/24/outline'
import apiClient from '../../../lib/api'

interface Notification {
    id: string
    title: string
    message: string
    type: string
    is_read: boolean
    created_at: string
}

const notificationTypeConfig = {
    job_match: {
        label: 'Job Match',
        color: 'bg-green-100 text-green-800',
        icon: JobIcon
    },
    application_update: {
        label: 'Application Update',
        color: 'bg-blue-100 text-blue-800',
        icon: EnvelopeIcon
    },
    system: {
        label: 'System',
        color: 'bg-gray-100 text-gray-800',
        icon: BellIcon
    },
    alert: {
        label: 'Alert',
        color: 'bg-red-100 text-red-800',
        icon: AlertIcon
    }
}

export default function NotificationsPage() {
    const [selectedType, setSelectedType] = useState<string>('all')
    const [showRead, setShowRead] = useState<boolean>(true)

    const { data: notifications, isLoading, refetch } = useQuery(
        'my-notifications',
        async () => {
            const response = await apiClient.get('/notifications/')
            return response.data
        }
    )

    const markAsRead = async (notificationId: string) => {
        try {
            await apiClient.put(`/notifications/${notificationId}/read`)
            refetch()
        } catch (error) {
            console.error('Error marking notification as read:', error)
        }
    }

    const deleteNotification = async (notificationId: string) => {
        if (!confirm('Are you sure you want to delete this notification?')) {
            return
        }

        try {
            await apiClient.delete(`/notifications/${notificationId}`)
            refetch()
        } catch (error) {
            console.error('Error deleting notification:', error)
        }
    }

    const markAllAsRead = async () => {
        try {
            const unreadNotifications = notifications?.filter((n: Notification) => !n.is_read) || []
            await Promise.all(
                unreadNotifications.map((n: Notification) =>
                    apiClient.put(`/notifications/${n.id}/read`)
                )
            )
            refetch()
        } catch (error) {
            console.error('Error marking all notifications as read:', error)
        }
    }

    const filteredNotifications = notifications?.filter((notification: Notification) => {
        const typeMatch = selectedType === 'all' || notification.type === selectedType
        const readMatch = showRead || !notification.is_read
        return typeMatch && readMatch
    }) || []

    const unreadCount = notifications?.filter((n: Notification) => !n.is_read).length || 0

    return (
        <div className="space-y-6">
            <div className="flex justify-between items-center">
                <div>
                    <h1 className="text-2xl font-bold text-gray-900">Notifications</h1>
                    <p className="text-gray-600">
                        {unreadCount > 0 ? `${unreadCount} unread notifications` : 'All caught up!'}
                    </p>
                </div>
                {unreadCount > 0 && (
                    <button
                        onClick={markAllAsRead}
                        className="btn btn-secondary"
                    >
                        Mark All as Read
                    </button>
                )}
            </div>

            {/* Filters */}
            <div className="card">
                <div className="flex flex-wrap gap-4">
                    <div>
                        <label className="label">Type</label>
                        <select
                            value={selectedType}
                            onChange={(e) => setSelectedType(e.target.value)}
                            className="input"
                        >
                            <option value="all">All Types</option>
                            {Object.entries(notificationTypeConfig).map(([type, config]) => (
                                <option key={type} value={type}>
                                    {config.label}
                                </option>
                            ))}
                        </select>
                    </div>
                    <div className="flex items-center">
                        <label className="flex items-center">
                            <input
                                type="checkbox"
                                checked={showRead}
                                onChange={(e) => setShowRead(e.target.checked)}
                                className="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
                            />
                            <span className="ml-2 text-sm text-gray-700">Show read notifications</span>
                        </label>
                    </div>
                </div>
            </div>

            {/* Notifications List */}
            <div className="space-y-4">
                {isLoading ? (
                    <div className="space-y-4">
                        {[...Array(5)].map((_, i) => (
                            <div key={i} className="card animate-pulse">
                                <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
                                <div className="h-3 bg-gray-200 rounded w-1/2 mb-4"></div>
                                <div className="h-3 bg-gray-200 rounded w-full"></div>
                            </div>
                        ))}
                    </div>
                ) : filteredNotifications.length > 0 ? (
                    filteredNotifications.map((notification: Notification) => {
                        const typeInfo = notificationTypeConfig[notification.type as keyof typeof notificationTypeConfig] || notificationTypeConfig.system
                        const TypeIcon = typeInfo.icon

                        return (
                            <div
                                key={notification.id}
                                className={`card ${!notification.is_read ? 'border-l-4 border-l-blue-500 bg-blue-50' : ''}`}
                            >
                                <div className="flex justify-between items-start mb-4">
                                    <div className="flex-1">
                                        <div className="flex items-center space-x-2 mb-2">
                                            <TypeIcon className="h-5 w-5 text-gray-400" />
                                            <h3 className="text-lg font-semibold text-gray-900">
                                                {notification.title}
                                            </h3>
                                            {!notification.is_read && (
                                                <span className="w-2 h-2 bg-blue-500 rounded-full"></span>
                                            )}
                                        </div>
                                        <p className="text-gray-700 mb-2">
                                            {notification.message}
                                        </p>
                                        <div className="flex items-center space-x-4 text-sm text-gray-500">
                                            <span>
                                                {formatDistanceToNow(new Date(notification.created_at), { addSuffix: true })}
                                            </span>
                                            <span className={`badge ${typeInfo.color}`}>
                                                {typeInfo.label}
                                            </span>
                                        </div>
                                    </div>
                                </div>

                                <div className="flex justify-between items-center">
                                    <div className="flex space-x-2">
                                        {!notification.is_read && (
                                            <button
                                                onClick={() => markAsRead(notification.id)}
                                                className="btn btn-secondary flex items-center"
                                            >
                                                <CheckIcon className="h-4 w-4 mr-1" />
                                                Mark as Read
                                            </button>
                                        )}
                                    </div>
                                    <div className="flex space-x-2">
                                        <button
                                            onClick={() => deleteNotification(notification.id)}
                                            className="btn btn-danger flex items-center"
                                        >
                                            <TrashIcon className="h-4 w-4 mr-1" />
                                            Delete
                                        </button>
                                    </div>
                                </div>
                            </div>
                        )
                    })
                ) : (
                    <div className="text-center py-12">
                        <BellIcon className="mx-auto h-12 w-12 text-gray-400" />
                        <h3 className="mt-2 text-sm font-medium text-gray-900">No notifications found</h3>
                        <p className="mt-1 text-sm text-gray-500">
                            {selectedType === 'all'
                                ? "You don't have any notifications yet."
                                : `No ${selectedType} notifications found.`
                            }
                        </p>
                    </div>
                )}
            </div>
        </div>
    )
}
