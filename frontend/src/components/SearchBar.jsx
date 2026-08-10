import { useState } from "react";
import { getRecommendations } from "../services/api";
import BookCard from "./BookCard";

function SearchBar() {

    const [book, setBook] = useState("");
    const [results, setResults] = useState([]);


    const handleSearch = async () => {

        if (!book.trim()) return;


        try {

            const data = await getRecommendations(book);

            setResults(data.data);

        }
        catch(error) {

            console.log(error);

        }

    };


    return (

        <div className="search-container">


            <div className="search-box">

                <input

                    placeholder="Search a book..."

                    value={book}

                    onChange={(e)=>setBook(e.target.value)}

                />


                <button onClick={handleSearch}>
                    Search ✿
                </button>

            </div>



            <div className="results">

                {
                    results.map((book)=>(

                        <BookCard
                            key={book.book_id}
                            book={book}
                        />

                    ))
                }

            </div>


        </div>

    );

}


export default SearchBar;