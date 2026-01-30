import React from 'react';

const Header: React.FC = () => {
    return (
        <header className="bg-green-700 text-white p-4 shadow-md">
            <div className="container mx-auto flex justify-between items-center">
                <h1 className="text-2xl font-bold">AgriDoctor</h1>
                <nav>
                    <ul className="flex space-x-4">
                        <li><a href="#" className="hover:text-green-200">Dashboard</a></li>
                        <li><a href="#" className="hover:text-green-200">Alerts</a></li>
                        <li><a href="#" className="hover:text-green-200">Settings</a></li>
                    </ul>
                </nav>
            </div>
        </header>
    );
};

export default Header;
