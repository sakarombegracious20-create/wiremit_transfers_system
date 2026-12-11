export default function Dashboard() {
    return (
      <div>
        <h1 className="text-2xl font-bold text-gray-800">
          Dashboard
        </h1>
  
        <p className="text-gray-500 mt-2">
          Welcome to your Wiremit dashboard.
        </p>
  
        <div className="grid grid-cols-1 md:grid-cols-3 gap-5 mt-8">
          <div className="bg-white p-6 rounded-xl shadow-sm">
            <p className="text-gray-500">Account Balance</p>
            <h2 className="text-2xl font-bold mt-2">$0.00</h2>
          </div>
  
          <div className="bg-white p-6 rounded-xl shadow-sm">
            <p className="text-gray-500">Total Transfers</p>
            <h2 className="text-2xl font-bold mt-2">0</h2>
          </div>
  
          <div className="bg-white p-6 rounded-xl shadow-sm">
            <p className="text-gray-500">Pending Transfers</p>
            <h2 className="text-2xl font-bold mt-2">0</h2>
          </div>
        </div>
      </div>
    );
  }