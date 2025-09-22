import { NextRequest, NextResponse } from 'next/server'
import { getServerSession } from 'next-auth'
import { authOptions } from '../../auth/[...nextauth]/authOptions'

// Mock data - replace with actual database calls
const mockApplications = [
    {
        id: '1',
        jobTitle: 'Senior Frontend Developer',
        company: 'Tech Corp',
        applicantName: 'John Doe',
        applicantEmail: 'john@example.com',
        status: 'pending',
        appliedAt: '2024-01-20',
        resumeUrl: '/resume1.pdf',
        coverLetter: 'I am very interested in this position...'
    },
    {
        id: '2',
        jobTitle: 'Product Manager',
        company: 'Innovation Labs',
        applicantName: 'Jane Smith',
        applicantEmail: 'jane@example.com',
        status: 'reviewed',
        appliedAt: '2024-01-19',
        resumeUrl: '/resume2.pdf',
        coverLetter: 'With 5 years of experience...'
    },
    {
        id: '3',
        jobTitle: 'UX Designer',
        company: 'Design Studio',
        applicantName: 'Bob Johnson',
        applicantEmail: 'bob@example.com',
        status: 'accepted',
        appliedAt: '2024-01-18',
        resumeUrl: '/resume3.pdf'
    },
    {
        id: '4',
        jobTitle: 'Backend Engineer',
        company: 'Data Systems Inc',
        applicantName: 'Alice Brown',
        applicantEmail: 'alice@example.com',
        status: 'rejected',
        appliedAt: '2024-01-17',
        resumeUrl: '/resume4.pdf'
    }
]

// GET /api/admin/applications
export async function GET(request: NextRequest) {
    try {
        const session = await getServerSession(authOptions)
        
        if (!session || session.user.role !== 'admin') {
            return NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
        }

        const { searchParams } = new URL(request.url)
        const search = searchParams.get('search') || ''
        const status = searchParams.get('status') || 'all'

        // Filter applications based on search criteria
        let filteredApplications = mockApplications

        if (search) {
            filteredApplications = filteredApplications.filter(application =>
                application.jobTitle.toLowerCase().includes(search.toLowerCase()) ||
                application.company.toLowerCase().includes(search.toLowerCase()) ||
                application.applicantName.toLowerCase().includes(search.toLowerCase()) ||
                application.applicantEmail.toLowerCase().includes(search.toLowerCase())
            )
        }

        if (status !== 'all') {
            filteredApplications = filteredApplications.filter(application => application.status === status)
        }

        return NextResponse.json({
            applications: filteredApplications,
            total: filteredApplications.length
        })
    } catch (error) {
        console.error('Error fetching applications:', error)
        return NextResponse.json({ error: 'Internal server error' }, { status: 500 })
    }
}

// PUT /api/admin/applications/:id
export async function PUT(
    request: NextRequest,
    { params }: { params: { id: string } }
) {
    try {
        const session = await getServerSession(authOptions)
        
        if (!session || session.user.role !== 'admin') {
            return NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
        }

        const { status: newStatus } = await request.json()

        if (!['pending', 'reviewed', 'accepted', 'rejected'].includes(newStatus)) {
            return NextResponse.json({ error: 'Invalid status' }, { status: 400 })
        }

        // Mock implementation - replace with actual database update
        const applicationIndex = mockApplications.findIndex(app => app.id === params.id)
        if (applicationIndex === -1) {
            return NextResponse.json({ error: 'Application not found' }, { status: 404 })
        }

        mockApplications[applicationIndex] = {
            ...mockApplications[applicationIndex],
            status: newStatus
        }

        return NextResponse.json({ application: mockApplications[applicationIndex] })
    } catch (error) {
        console.error('Error updating application:', error)
        return NextResponse.json({ error: 'Internal server error' }, { status: 500 })
    }
}