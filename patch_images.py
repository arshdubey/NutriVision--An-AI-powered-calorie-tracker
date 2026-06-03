import re

def update_app_js():
    path = r'c:\Users\arshd\OneDrive\Desktop\github project\calorie tracker\frontend\app.js'
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Capture button replacement
    old_capture = """    const canvas = document.createElement('canvas');
    canvas.width = cameraFeed.videoWidth;
    canvas.height = cameraFeed.videoHeight;
    canvas.getContext('2d').drawImage(cameraFeed, 0, 0);
    
    currentImageBase64 = canvas.toDataURL('image/jpeg', 0.8);"""

    new_capture = """    const canvas = document.createElement('canvas');
    const MAX_DIM = 800;
    let w = cameraFeed.videoWidth;
    let h = cameraFeed.videoHeight;
    if (w > h && w > MAX_DIM) { h *= MAX_DIM / w; w = MAX_DIM; }
    else if (h > MAX_DIM) { w *= MAX_DIM / h; h = MAX_DIM; }
    
    canvas.width = w;
    canvas.height = h;
    canvas.getContext('2d').drawImage(cameraFeed, 0, 0, w, h);
    
    currentImageBase64 = canvas.toDataURL('image/jpeg', 0.6);"""

    # File handle replacement
    old_handle = """function handleFile(file) {
    const reader = new FileReader();
    reader.onload = (e) => {
        currentImageBase64 = e.target.result;
        showPreview(currentImageBase64);
    };
    reader.readAsDataURL(file);
}"""

    new_handle = """function handleFile(file) {
    const reader = new FileReader();
    reader.onload = (e) => {
        const img = new Image();
        img.onload = () => {
            const canvas = document.createElement('canvas');
            const MAX_DIM = 800;
            let w = img.width;
            let h = img.height;
            if (w > h && w > MAX_DIM) { h *= MAX_DIM / w; w = MAX_DIM; }
            else if (h > MAX_DIM) { w *= MAX_DIM / h; h = MAX_DIM; }
            
            canvas.width = w;
            canvas.height = h;
            canvas.getContext('2d').drawImage(img, 0, 0, w, h);
            
            currentImageBase64 = canvas.toDataURL('image/jpeg', 0.6);
            showPreview(currentImageBase64);
        };
        img.src = e.target.result;
    };
    reader.readAsDataURL(file);
}"""

    content = content.replace(old_capture, new_capture)
    content = content.replace(old_handle, new_handle)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

update_app_js()
print("Updated app.js")
