(function() {
    console.log("🚀 Click-to-Copy activated on The Hindu! Click any article text to copy.");

    document.body.addEventListener('click', function(event) {
        // Find the text block you clicked
        let target = event.target;
        
        // Grab the textual content while filtering empty blocks
        let cleanText = target.innerText ? target.innerText.trim() : target.textContent.trim();
        
        if (cleanText.length > 0) {
            // Don't trigger default navigation if clicking a headline link
            event.preventDefault();
            event.stopPropagation();

            // Execute the system copy process
            navigator.clipboard.writeText(cleanText).then(() => {
                // Visual Indicator: Flashes background yellow to show it copied
                let originalBg = target.style.backgroundColor;
                target.style.backgroundColor = '#fff3cd';
                setTimeout(() => {
                    target.style.backgroundColor = originalBg;
                }, 400);
                
                console.log("📋 Copied Text:", cleanText);
            }).catch(err => {
                console.error("Could not copy text: ", err);
            });
        }
    }, true); // Using capturing phase to catch clicks before site scripts stop them
})();
