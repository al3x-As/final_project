function scrollCarousel(distance) {
  
  // Finds and selects the HTML element with the class name "card-container"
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