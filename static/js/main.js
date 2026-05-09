// Finance Tracker - Main JavaScript

// Format currency with Bengali locale
function formatCurrency(amount, symbol = '৳') {
    return symbol + amount.toLocaleString('en-BD', { minimumFractionDigits: 2 });
}

// Format date to Bengali format
function formatDate(date) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(date).toLocaleDateString('bn-BD', options);
}

// Show modal with backdrop
function showModal(modalId) {
    document.getElementById(modalId).classList.remove('hidden');
    document.body.style.overflow = 'hidden';
}

// Close modal
function closeModal(modalId = 'modalContainer') {
    document.getElementById(modalId).innerHTML = '';
    document.body.style.overflow = '';
}

// Confirm action with custom message
function confirmAction(url, message = 'আপনি কি নিশ্চিত?') {
    if (confirm(message)) {
        window.location.href = url;
    }
}

// Quick add transaction
function showQuickAdd(type) {
    const modal = `
    <div class="fixed inset-0 z-50 flex items-center justify-center modal-backdrop" onclick="closeModal(event)">
        <div class="glass rounded-2xl p-6 w-full max-w-md mx-4 animate-fade-in" onclick="event.stopPropagation()">
            <div class="flex justify-between items-center mb-6">
                <h3 class="text-xl font-bold">${type === 'income' ? 'আয় যোগ করুন' : 'খরচ যোগ করুন'}</h3>
                <button onclick="closeModal()" class="p-2 hover:bg-slate-700 rounded-lg"><i class="fas fa-times"></i></button>
            </div>
            <form action="/transactions/add" method="POST" class="space-y-4">
                <input type="hidden" name="type" value="${type}">
                <div>
                    <label class="block text-sm text-slate-400 mb-2">বিবরণ</label>
                    <input type="text" name="description" required
                           class="w-full bg-slate-800 border border-slate-600 rounded-xl py-2 px-4 focus:outline-none focus:border-primary"
                           placeholder="${type === 'income' ? 'যেমন: বেতন' : 'যেমন: বাজার'}">
                </div>
                <div>
                    <label class="block text-sm text-slate-400 mb-2">পরিমাণ</label>
                    <input type="number" step="0.01" name="amount" required
                           class="w-full bg-slate-800 border border-slate-600 rounded-xl py-2 px-4 focus:outline-none focus:border-primary"
                           placeholder="0.00">
                </div>
                <div>
                    <label class="block text-sm text-slate-400 mb-2">ক্যাটাগরি</label>
                    <select name="category_id" required
                            class="w-full bg-slate-800 border border-slate-600 rounded-xl py-2 px-4 focus:outline-none focus:border-primary">
                        <option value="">নির্বাচন করুন</option>
                    </select>
                </div>
                <div>
                    <label class="block text-sm text-slate-400 mb-2">অ্যাকাউন্ট</label>
                    <select name="account_id" required
                            class="w-full bg-slate-800 border border-slate-600 rounded-xl py-2 px-4 focus:outline-none focus:border-primary">
                        <option value="">নির্বাচন করুন</option>
                    </select>
                </div>
                <div>
                    <label class="block text-sm text-slate-400 mb-2">তারিখ</label>
                    <input type="date" name="date" value="${new Date().toISOString().split('T')[0]}" required
                           class="w-full bg-slate-800 border border-slate-600 rounded-xl py-2 px-4 focus:outline-none focus:border-primary">
                </div>
                <div>
                    <label class="block text-sm text-slate-400 mb-2">নোট (ঐচ্ছিক)</label>
                    <textarea name="notes" rows="2"
                              class="w-full bg-slate-800 border border-slate-600 rounded-xl py-2 px-4 focus:outline-none focus:border-primary"
                              placeholder="অতিরিক্ত তথ্য..."></textarea>
                </div>
                <div class="flex gap-3 pt-4">
                    <button type="button" onclick="closeModal()" class="flex-1 px-4 py-2 bg-slate-700 rounded-xl hover:bg-slate-600">বাতিল</button>
                    <button type="submit" class="flex-1 px-4 py-2 bg-${type === 'income' ? 'success' : 'danger'} rounded-xl hover:opacity-90">সংরক্ষণ</button>
                </div>
            </form>
        </div>
    </div>
    `;
    document.getElementById('modalContainer').innerHTML = modal;
}

// Copy to clipboard
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showToast('কপি হয়েছে!', 'success');
    }).catch(() => {
        showToast('কপি করতে ব্যর্থ', 'error');
    });
}

// Show toast notification
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `fixed bottom-4 right-4 px-6 py-3 rounded-xl shadow-lg z-50 animate-slide-up ${
        type === 'success' ? 'bg-success text-white' :
        type === 'error' ? 'bg-danger text-white' :
        'bg-primary text-white'
    }`;
    toast.innerHTML = `<i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'exclamation-circle' : 'info-circle'} mr-2"></i>${message}`;
    document.body.appendChild(toast);
    setTimeout(() => toast.remove(), 3000);
}

// Search functionality
function searchItems(query, items) {
    const lowerQuery = query.toLowerCase();
    return items.filter(item => 
        item.name.toLowerCase().includes(lowerQuery) ||
        item.description?.toLowerCase().includes(lowerQuery)
    );
}

// Export data to CSV
function exportToCSV(data, filename) {
    const headers = Object.keys(data[0]);
    const csv = [headers.join(','), ...data.map(row => headers.map(h => row[h]).join(','))].join('\n');
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    URL.revokeObjectURL(url);
}

// Chart.js default config
Chart.defaults.color = '#94a3b8';
Chart.defaults.borderColor = '#334155';

// Initialize tooltips
document.addEventListener('DOMContentLoaded', () => {
    const tooltips = document.querySelectorAll('[data-tooltip]');
    tooltips.forEach(el => {
        el.classList.add('tooltip');
    });
});

// Sidebar toggle for mobile
function toggleSidebar() {
    const sidebar = document.getElementById('sidebar');
    sidebar.classList.toggle('-translate-x-full');
}

// Auto-dismiss flash messages
setTimeout(() => {
    document.querySelectorAll('.flash-message').forEach(el => {
        el.style.opacity = '0';
        setTimeout(() => el.remove(), 300);
    });
}, 5000);