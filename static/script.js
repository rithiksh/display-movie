function getmovie(){
    fetch('/recomandeation')
    .then(response => response.json())
    .then(data => {
        document.getElementById("movietitle").innerText = data.title;
        document.getElementById("movieimage").src = 'static/' + data.image;
    })
    .catch(error => console.error('Error:', error));
}

function book(title){
    alert(`You booked this movie: ${title}`);
}

function details(title){
    alert(`Movie: ${title}\nCategory: Comedy\nRating: 5 stars`);
}

function fav(title){
    alert(`You added ${title} to favorites`);
}

function trailer(title){
    alert(`Please wait, ${title} trailer is loading...`);
}