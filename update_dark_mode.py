import os

def update_index_html():
    path = r'c:\Users\arshd\OneDrive\Desktop\github project\calorie tracker\frontend\index.html'
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    replacements = {
        "primary: '#8b5cf6',": "primary: '#4169e1',",
        "secondary: '#f43f5e',": "secondary: '#38bdf8',",
        "dark: '#0f172a',": "dark: '#1e3a8a',",
        "light: '#f8fafc'": "light: '#eff6ff'",
        
        '<body class="bg-gradient-to-br from-indigo-50 via-purple-50 to-pink-50 text-gray-800': '<body class="bg-gradient-to-br from-slate-900 via-blue-900 to-slate-900 text-gray-100',
        
        '<header class="w-full bg-white/70 backdrop-blur-md shadow-sm sticky top-0 z-50 border-b border-white/50">': '<header class="w-full bg-slate-900/80 backdrop-blur-md shadow-sm sticky top-0 z-50 border-b border-slate-700">',
        'text-xl font-bold text-dark': 'text-xl font-bold text-white',
        'text-gray-500 hover:text-primary': 'text-gray-400 hover:text-primary',
        
        '<section id="scannerSection" class="bg-white/80 backdrop-blur-md rounded-3xl shadow-xl shadow-purple-500/5 border border-white': '<section id="scannerSection" class="bg-slate-800/80 backdrop-blur-md rounded-3xl shadow-xl shadow-blue-900/50 border border-slate-700',
        'bg-gray-100 rounded-xl': 'bg-slate-700/50 rounded-xl',
        'border-gray-300 rounded-xl flex flex-col items-center justify-center gap-2 text-gray-500 hover:bg-gray-50': 'border-slate-600 rounded-xl flex flex-col items-center justify-center gap-2 text-gray-400 hover:bg-slate-700/50',
        
        'bg-gradient-to-r from-violet-500 to-fuchsia-500 hover:from-violet-600 hover:to-fuchsia-600 text-white': 'bg-gradient-to-r from-blue-600 to-blue-500 hover:from-blue-500 hover:to-blue-400 text-white',
        'shadow-violet-500/30': 'shadow-blue-500/30',
        
        'bg-gray-200 hover:bg-gray-300 text-gray-700': 'bg-slate-700 hover:bg-slate-600 text-gray-200',
        
        'bg-gradient-to-r from-emerald-400 to-emerald-600 hover:from-emerald-500 hover:to-emerald-700 text-white py-3': 'bg-gradient-to-r from-indigo-500 to-indigo-400 hover:from-indigo-400 hover:to-indigo-300 text-white py-3',
        'shadow-emerald-500/30': 'shadow-indigo-500/30',
        
        'hidden bg-red-50 border-l-4 border-red-500': 'hidden bg-red-900/50 border-l-4 border-red-500',
        'text-sm text-red-700': 'text-sm text-red-200',
        
        '<section id="resultsSection" class="hidden bg-white/80 backdrop-blur-md rounded-3xl shadow-xl shadow-purple-500/5 border border-white': '<section id="resultsSection" class="hidden bg-slate-800/80 backdrop-blur-md rounded-3xl shadow-xl shadow-blue-900/50 border border-slate-700',
        'text-xl font-bold capitalize text-dark': 'text-xl font-bold capitalize text-white',
        'text-sm text-gray-500">Estimated': 'text-sm text-gray-400">Estimated',
        
        'border-y border-gray-100': 'border-y border-slate-700',
        'class="text-gray-100" stroke-width="3"': 'class="text-slate-700" stroke-width="3"',
        
        'group border border-gray-100 rounded-xl': 'group border border-slate-700 rounded-xl',
        'bg-gray-50 hover:bg-gray-100 transition': 'bg-slate-800/50 hover:bg-slate-700/50 transition',
        'bg-white text-sm text-gray-600': 'bg-slate-800 text-sm text-gray-300',
        
        'bg-gradient-to-r from-slate-800 to-slate-900 hover:from-black hover:to-black text-white py-3': 'bg-gradient-to-r from-blue-700 to-blue-900 hover:from-blue-600 hover:to-blue-800 text-white py-3',
        
        'bg-white/95 backdrop-blur-xl w-full max-w-md h-[80vh] sm:h-auto sm:max-h-[80vh] sm:rounded-3xl rounded-t-3xl flex flex-col shadow-2xl shadow-purple-900/20 animate-slide-up border border-white/50': 'bg-slate-900/95 backdrop-blur-xl w-full max-w-md h-[80vh] sm:h-auto sm:max-h-[80vh] sm:rounded-3xl rounded-t-3xl flex flex-col shadow-2xl shadow-blue-900/50 animate-slide-up border border-slate-700',
        
        'p-4 border-b flex': 'p-4 border-b border-slate-700 flex',
        'text-lg font-bold">': 'text-lg font-bold text-white">',
        'p-2 text-gray-500 hover:bg-gray-100': 'p-2 text-gray-400 hover:bg-slate-800',
        
        'p-6 bg-gray-50 border-b">': 'p-6 bg-slate-800/50 border-b border-slate-700">',
        'text-sm font-medium text-gray-600': 'text-sm font-medium text-gray-400',
        'text-sm font-bold text-dark': 'text-sm font-bold text-white',
        'w-full bg-gray-200 rounded-full': 'w-full bg-slate-700 rounded-full',
    }

    for old, new in replacements.items():
        content = content.replace(old, new)
        
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

def update_app_js():
    path = r'c:\Users\arshd\OneDrive\Desktop\github project\calorie tracker\frontend\app.js'
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    replacements = {
        "border-b border-gray-50": "border-b border-slate-700",
        'text-gray-500': 'text-gray-400',
        'text-gray-800': 'text-gray-200',
        'bg-white rounded-lg shadow-sm border border-gray-50': 'bg-slate-800 rounded-lg shadow-sm border border-slate-700',
        'text-dark capitalize': 'text-white capitalize'
    }

    for old, new in replacements.items():
        content = content.replace(old, new)
        
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

update_index_html()
update_app_js()
print("Done!")
