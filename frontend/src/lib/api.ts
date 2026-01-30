const API_URL = 'http://localhost:8000/api';

export const uploadImage = async (file: File) => {
    const formData = new FormData();
    formData.append('file', file);

    const response = await fetch(`${API_URL}/data/upload/image`, {
        method: 'POST',
        body: formData,
    });

    if (!response.ok) {
        throw new Error('Image upload failed');
    }

    return response.json();
};

export const fetchHealth = async () => {
    const response = await fetch('http://localhost:8000/health');
    if (!response.ok) {
        throw new Error('Backend not reachable');
    }
    return response.json();
}
