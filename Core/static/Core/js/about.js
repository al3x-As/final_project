function scrollCarousel(distance) {
  
  // Finds and store the element inside ''
  const card = document.querySelector('.card-container');
  
  // Checks if the element was actually found on the page to prevent errors
  if (card) {    
    // Scrolls the element horizontally by the specified pixel distance
    card.scrollBy({
      left: distance,     
      behavior: 'smooth'  
    });
    
  }
}