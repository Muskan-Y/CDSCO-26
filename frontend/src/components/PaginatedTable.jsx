import { useState } from "react";

export default function PaginatedTable({ rows, pageSize = 5 }) {
  const [page, setPage] = useState(0);

  if (!rows || rows.length === 0) return null;

  const start = page * pageSize;
  const end = start + pageSize;
  const pageRows = rows.slice(start, end);

  const totalPages = Math.ceil(rows.length / pageSize);

  return (
    <div>
      <table border="1" cellPadding="6" style={{ borderCollapse: "collapse" }}>
        <thead>
          <tr>
            {Object.keys(pageRows[0]).map((col) => (
              <th key={col}>{col}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {pageRows.map((row, i) => (
            <tr key={i}>
              {Object.values(row).map((val, j) => (
                <td key={j}>{String(val)}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>

      {/* ✅ Pagination controls */}
      <div style={{ marginTop: "10px" }}>
        <button
          disabled={page === 0}
          onClick={() => setPage(page - 1)}
        >
          Prev
        </button>

        <span style={{ margin: "0 10px" }}>
          Page {page + 1} of {totalPages}
        </span>

        <button
          disabled={page + 1 >= totalPages}
          onClick={() => setPage(page + 1)}
        >
          Next
        </button>
      </div>
    </div>
  );
}