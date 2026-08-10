import { useState } from "react";
import { motion } from "framer-motion";

import Navbar from "../components/Navbar";
import BookCard from "../components/BookCard";

import { searchBooks } from "../services/api";

import "../App.css";


function Explore(){


const [query,setQuery]=useState("");

const [books,setBooks]=useState([]);



const handleSearch = async()=>{


try{


const data = await searchBooks(query);


setBooks(data.data);


}

catch(error){

console.log(error);

}


};



return (

<>


<Navbar/>


<section className="explore-page">


<motion.h1

initial={{opacity:0,y:30}}

animate={{opacity:1,y:0}}

>

Explore Books 🌸

</motion.h1>



<p>
Find stories that match your heart ✨
</p>



<div className="search-box">


<input

placeholder="Search a book..."

value={query}

onChange={(e)=>setQuery(e.target.value)}

/>



<button onClick={handleSearch}>

Search ✿

</button>


</div>




<div className="book-grid">


{

books.map((book)=>(


<BookCard

key={book.book_id}

book={book}

/>


))

}


</div>



</section>


</>

);


}


export default Explore;