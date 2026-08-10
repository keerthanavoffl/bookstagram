import { motion } from "framer-motion";


function BookCard({book}) {


return (

<motion.div

className="book-card"

whileHover={{
    scale:1.05
}}

>


<img

src={book.cover_image}

alt={book.title}

/>


<h3>
{book.title}
</h3>


<p>
{book.author}
</p>


<span>
⭐ {book.average_rating}
</span>


</motion.div>


);


}


export default BookCard;