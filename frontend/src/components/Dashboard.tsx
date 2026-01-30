import React, { useState } from 'react';
import Header from './Header';

const Dashboard: React.FC = () => {
    const [stats] = useState({
        fieldHealth: 'Good',
        soilMoisture: '45%',
        temperature: '28°C',
        alerts: 2
    });

    return (
        <div className="min-h-screen bg-gray-100">
            <Header />
            <main className="container mx-auto p-6">
                <h2 className="text-3xl font-semibold mb-6">Field Monitoring Dashboard</h2>

                <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
                    <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-gray-500 text-sm">Overall Health</h3>
                        <p className="text-2xl font-bold text-green-600">{stats.fieldHealth}</p>
                    </div>
                    <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-gray-500 text-sm">Soil Moisture</h3>
                        <p className="text-2xl font-bold text-blue-600">{stats.soilMoisture}</p>
                    </div>
                    <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-gray-500 text-sm">Temperature</h3>
                        <p className="text-2xl font-bold text-orange-600">{stats.temperature}</p>
                    </div>
                    <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-gray-500 text-sm">Active Alerts</h3>
                        <p className="text-2xl font-bold text-red-600">{stats.alerts}</p>
                    </div>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-xl font-semibold mb-4">Live Map</h3>
                        <div className="bg-gray-200 h-64 flex items-center justify-center rounded">
                            <span className="text-gray-500">Map Integration Placeholder</span>
                        </div>
                    </div>
                    <div className="bg-white p-6 rounded-lg shadow">
                        <h3 className="text-xl font-semibold mb-4">Recent Alerts</h3>
                        <ul className="space-y-3">
                            <li className="p-3 bg-red-50 text-red-700 rounded border border-red-200">
                                <strong>Warning:</strong> Low nitrogen levels detected in Sector 4.
                            </li>
                            <li className="p-3 bg-yellow-50 text-yellow-700 rounded border border-yellow-200">
                                <strong>Advisory:</strong> High pest risk in Sector 2 due to humidity.
                            </li>
                        </ul>
                    </div>
                </div>
            </main>
        </div>
    );
};

export default Dashboard;
