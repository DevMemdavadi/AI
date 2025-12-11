function Footer() {
  return (
    <footer className="bg-primary text-white py-3 w-100">
      <div className="text-center">
        <p className="mb-1">
          &copy; {new Date().getFullYear()} Complaint Management System
        </p>
        <p className="small mb-0">
          Designed & Developed by <strong>Dev</strong>
        </p>
      </div>
    </footer>
  );
}

export default Footer;
