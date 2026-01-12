
import re

def generate_video_html(index):
    return f"""
<!-- Scrolly Video Section {index} -->
<div class="sequence-trigger" id="sequence-{index}" data-index="{index}" style="height: 300vh; position: relative;">
    <div class="sticky-wrapper" style="position: sticky; top: 0; height: 100vh; display: flex; justify-content: center; align-items: center; padding: 2rem;">
        <div class="canvas-container" style="width: 100%; max-width: 800px; aspect-ratio: 9/16; max-height: 80vh; background: #000; border-radius: 20px; overflow: hidden; box-shadow: 0 10px 30px rgba(0,0,0,0.5);">
            <canvas id="canvas-{index}" style="width: 100%; height: 100%; display: block;"></canvas>
        </div>
    </div>
</div>
"""

def update_html():
    with open("index.html", "r") as f:
        html = f.read()

    # Split by tip sections
    # The pattern is <section class="tip-section"><h2>XX. Title</h2> ... </section>
    # We want to insert the video AFTER each section.
    
    # First, let's remove the old manual video section if it exists
    html = re.sub(r'<!-- Scrolly Video Section -->.*?<div id="sequence-trigger".*?</div>\s*</div>', '', html, flags=re.DOTALL)
    
    # Now split by sections
    parts = re.split(r'(</section>)', html)
    
    new_html_parts = []
    video_counter = 1
    
    for part in parts:
        new_html_parts.append(part)
        if part == "</section>":
            if video_counter <= 8:
                new_html_parts.append(generate_video_html(video_counter))
                video_counter += 1
    
    new_html = "".join(new_html_parts)
    
    # Now update the Script
    # We need a robust script to handle multiple canvases
    
    script_content = """
    <script>
        const loader = document.getElementById('loader');
        const progressSpan = document.getElementById('progress');
        const debugLog = document.getElementById('debug-log');

        function log(msg) {
            console.log(msg);
        }
        
        // Configuration
        const sequences = [];
        const totalSequences = 8;
        
        // Data structure for each sequence
        for (let i = 1; i <= totalSequences; i++) {
            sequences.push({
                id: i,
                canvas: document.getElementById(`canvas-${i}`),
                container: document.getElementById(`sequence-${i}`),
                frames: [],
                frameCount: 0, // Will be detected or fixed
                // Assuming ~46-60 frames per video based on previous check
                // We'll try to load up to 60, stop on 404? 
                // Or just hardcode a safe number or use the known counts?
                // frames_01: 46, frames_06: 46, frames_07: 56, frames_08: 59
                // Let's dynamic load or set a max.
                maxFrames: 60 
            });
        }

        // Global frame cache
        // structure: images[sequenceIndex][frameIndex]
        const images = {}; 

        let totalImagesToLoad = 0;
        let imagesLoaded = 0;
        let imagesFailed = 0;

        const initLoad = () => {
            // Estimate total images (just for progress bar)
            totalImagesToLoad = totalSequences * 45; // Approx
            
            sequences.forEach(seq => {
                images[seq.id] = [];
                loadSequenceImages(seq);
            });
        };

        const loadSequenceImages = (seq) => {
            let loadedCount = 0;
            // Try loading frames 1 to 60. 
            // If we get an error on e.g. 47, we assume that's the end.
            
            for (let i = 1; i <= 70; i++) {
                const img = new Image();
                // pad with 4 zeros: 0001
                const frameNum = i.toString().padStart(4, '0');
                const src = `assets/frames_${seq.id.toString().padStart(2, '0')}/frame_${frameNum}.webp`;
                
                img.src = src;
                
                img.onload = () => {
                    images[seq.id][i] = img; // Store at index
                    imagesLoaded++;
                    updateProgress();
                    
                    // Update max frame count for this sequence
                    if (i > seq.frameCount) seq.frameCount = i;
                    
                    // If this is the first frame, render it to init the canvas
                    if (i === 1) {
                        renderFrame(seq, 1);
                    }
                };
                
                img.onerror = () => {
                    // Likely end of sequence
                    // Don't count as failure for progress bar if it's just > count
                };
            }
        };

        const updateProgress = () => {
            // Rough progress
            const percent = Math.min(100, Math.round((imagesLoaded / (totalSequences * 40)) * 100));
            progressSpan.innerText = percent + '%';
            
            if (imagesLoaded > (totalSequences * 10)) { // Arbitrary threshold to start
               startGame();
            }
        };

        const startGame = () => {
            loader.style.opacity = 0;
            setTimeout(() => loader.style.display = 'none', 500);
            
            resizeCanvases();
        }

        const resizeCanvases = () => {
            sequences.forEach(seq => {
                const rect = seq.container.querySelector('.canvas-container').getBoundingClientRect();
                const dpr = window.devicePixelRatio || 1;
                seq.canvas.width = rect.width * dpr;
                seq.canvas.height = rect.height * dpr;
                
                // Re-render current
                // renderFrame(seq, ...); 
            });
        }

        const renderFrame = (seq, frameIndex) => {
            const ctx = seq.canvas.getContext('2d');
            const img = images[seq.id][frameIndex];
            
            if (!img) return;

            const canvas = seq.canvas;
            const canvasRatio = canvas.width / canvas.height;
            const imgRatio = img.width / img.height;
            
            let drawWidth, drawHeight, offsetX, offsetY;

            if (canvasRatio > imgRatio) {
                drawWidth = canvas.width;
                drawHeight = canvas.width / imgRatio;
                offsetX = 0;
                offsetY = (canvas.height - drawHeight) / 2;
            } else {
                drawWidth = canvas.height * imgRatio;
                drawHeight = canvas.height;
                offsetX = (canvas.width - drawWidth) / 2;
                offsetY = 0;
            }

            ctx.clearRect(0, 0, canvas.width, canvas.height);
            ctx.drawImage(img, offsetX, offsetY, drawWidth, drawHeight);
        };

        // Scroll listener
        window.addEventListener('scroll', () => {
            sequences.forEach(seq => {
                const rect = seq.container.getBoundingClientRect();
                const containerHeight = seq.container.offsetHeight;
                const windowHeight = window.innerHeight;
                
                // Calculate progress
                let scrollDistance = -rect.top;
                let maxScrollDistance = containerHeight - windowHeight;
                
                let progress = 0;
                if (maxScrollDistance > 0) {
                    progress = scrollDistance / maxScrollDistance;
                }
                
                progress = Math.max(0, Math.min(1, progress));
                
                // If visible or near visible
                if (rect.top < windowHeight && rect.bottom > 0) {
                    const maxFrame = seq.frameCount || 40; // fallback
                    const frameIndex = Math.min(
                        maxFrame,
                        Math.max(1, Math.floor(progress * maxFrame))
                    );
                    
                    requestAnimationFrame(() => renderFrame(seq, frameIndex));
                }
            });
        });

        window.addEventListener('resize', resizeCanvases);

        // Start
        initLoad();
    </script>
</body>
</html>
    """
    
    # This comment explains that we are replacing the existing script tag with the new multi-canvas script logic
    # Regex is necessary here because the HTML content is dynamic and simple string replacement might be brittle
    new_html = re.sub(r'<script>.*?</script>\s*</body>\s*</html>', script_content, new_html, flags=re.DOTALL)
    
    with open("index.html", "w") as f:
        f.write(new_html)

if __name__ == "__main__":
    update_html()
