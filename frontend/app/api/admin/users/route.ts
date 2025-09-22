import { NextRequest, NextResponse } from 'next/server'
import { getServerSession } from 'next-auth'
import { authOptions } from '../../auth/[...nextauth]/authOptions'

// Mock data - replace with actual database calls
const mockUsers = [
    {
        id: '1',
        name: 'John Doe',
        email: 'john@example.com',
        role: 'user',
        isActive: true,
        createdAt: '2024-01-01',
        lastLogin: '2024-01-20'
    },
    {
        id: '2',
        name: 'Jane Smith',
        email: 'jane@example.com',
        role: 'admin',
        isActive: true,
        createdAt: '2024-01-02',
        lastLogin: '2024-01-19'
    },
    {
        id: '3',
        name: 'Bob Johnson',
        email: 'bob@example.com',
        role: 'user',
        isActive: false,
        createdAt: '2024-01-03',
        lastLogin: '2024-01-15'
    }
]

// GET /api/admin/users
export async function GET(request: NextRequest) {
    try {
        const session = await getServerSession(authOptions)
        
        if (!session || session.user.role !== 'admin') {
            return NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
        }

        const { searchParams } = new URL(request.url)
        const search = searchParams.get('search') || ''
        const role = searchParams.get('role') || 'all'
        const status = searchParams.get('status') || 'all'

        // Filter users based on search criteria
        let filteredUsers = mockUsers

        if (search) {
            filteredUsers = filteredUsers.filter(user =>
                user.name.toLowerCase().includes(search.toLowerCase()) ||
                user.email.toLowerCase().includes(search.toLowerCase())
            )
        }

        if (role !== 'all') {
            filteredUsers = filteredUsers.filter(user => user.role === role)
        }

        if (status !== 'all') {
            const isActive = status === 'active'
            filteredUsers = filteredUsers.filter(user => user.isActive === isActive)
        }

        return NextResponse.json({
            users: filteredUsers,
            total: filteredUsers.length
        })
    } catch (error) {
        console.error('Error fetching users:', error)
        return NextResponse.json({ error: 'Internal server error' }, { status: 500 })
    }
}

// PUT /api/admin/users/:id
export async function PUT(
    request: NextRequest,
    { params }: { params: { id: string } }
) {
    try {
        const session = await getServerSession(authOptions)
        
        if (!session || session.user.role !== 'admin') {
            return NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
        }

        const { name, email, role, isActive } = await request.json()

        // Mock implementation - replace with actual database update
        const userIndex = mockUsers.findIndex(user => user.id === params.id)
        if (userIndex === -1) {
            return NextResponse.json({ error: 'User not found' }, { status: 404 })
        }

        mockUsers[userIndex] = {
            ...mockUsers[userIndex],
            name: name || mockUsers[userIndex].name,
            email: email || mockUsers[userIndex].email,
            role: role || mockUsers[userIndex].role,
            isActive: isActive !== undefined ? isActive : mockUsers[userIndex].isActive
        }

        return NextResponse.json({ user: mockUsers[userIndex] })
    } catch (error) {
        console.error('Error updating user:', error)
        return NextResponse.json({ error: 'Internal server error' }, { status: 500 })
    }
}

// DELETE /api/admin/users/:id
export async function DELETE(
    request: NextRequest,
    { params }: { params: { id: string } }
) {
    try {
        const session = await getServerSession(authOptions)
        
        if (!session || session.user.role !== 'admin') {
            return NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
        }

        // Mock implementation - replace with actual database deletion
        const userIndex = mockUsers.findIndex(user => user.id === params.id)
        if (userIndex === -1) {
            return NextResponse.json({ error: 'User not found' }, { status: 404 })
        }

        // Remove user from mock array
        mockUsers.splice(userIndex, 1)

        return NextResponse.json({ message: 'User deleted successfully' })
    } catch (error) {
        console.error('Error deleting user:', error)
        return NextResponse.json({ error: 'Internal server error' }, { status: 500 })
    }
}