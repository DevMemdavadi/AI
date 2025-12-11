import { useEffect, useState } from "react"
import { getUserComplaints } from "../services/api"

function DashboardPage() {
  const [complaints, setComplaints] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const userId = localStorage.getItem("userId")
    if (userId) {
      getUserComplaints(userId)
        .then(res => setComplaints(res.data))
        .finally(() => setLoading(false))
    }
  }, [])

  if (loading)
    return (
      <div className="container py-5 text-center">
        <div className="spinner-border mb-3"></div>
        <h5>Fetching your complaints...</h5>
      </div>
    )

  return (
    <div className="container py-4">
      <div className="card shadow-lg w-100 p-4">

        <h3 className="fw-bold text-primary mb-3">
          My Complaints
        </h3>

        {complaints.length === 0 && (
          <div className="alert alert-info text-center py-3">
            You have not submitted any complaints yet.
          </div>
        )}

        {complaints.length > 0 && (
          <div className="table-responsive mt-2">
            <table className="table table-hover align-middle shadow-sm">
              <thead className="table-dark">
                <tr>
                  <th>Category</th>
                  <th>Message</th>
                  <th>Status</th>
                  <th>Admin Note</th>
                  <th>Date</th>
                </tr>
              </thead>
              <tbody>
                {complaints.map(c => (
                  <tr key={c.id}>
                    <td className="fw-semibold">{c.category_name}</td>

                    <td title={c.message}>
                      {c.message.length > 40
                        ? c.message.substring(0, 40) + "..."
                        : c.message}
                    </td>

                    <td>
                      <span
                        className={`badge px-3 py-2 ${
                          c.status === "Resolved"
                            ? "bg-success"
                            : c.status === "Pending"
                            ? "bg-warning text-dark"
                            : "bg-secondary"
                        }`}
                      >
                        {c.status}
                      </span>
                    </td>

                    <td>{c.admin_note || "—"}</td>

                    <td>{new Date(c.created_at).toLocaleDateString()}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

      </div>
    </div>
  )
}

export default DashboardPage
