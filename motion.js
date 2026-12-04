if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const observer = new IntersectionObserver(entries => {
        for (const entry of entries) {
            if (entry.isIntersecting) {
                entry.target.classList.add('reveal');
                observer.unobserve(entry.target);
            }
        }
    }, {threshold:0.15});
    document.querySelectorAll('.story h2, article, .install > div, footer').forEach(element => observer.observe(element));
}
