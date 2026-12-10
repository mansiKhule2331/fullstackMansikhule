export default function Loading({ fullPage = false, label = "Loading..." }) {
  return (
    <div
      className={`d-flex flex-column align-items-center justify-content-center ${
        fullPage ? "vh-100" : "py-5"
      }`}
    >
      <div className="spinner-border text-primary" role="status" style={{ width: "2.5rem", height: "2.5rem" }}>
        <span className="visually-hidden">Loading...</span>
      </div>
      <p className="mt-3 text-muted">{label}</p>
    </div>
  );
}
