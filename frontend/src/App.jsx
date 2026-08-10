import { Routes, Route } from "react-router-dom";

import Home from "./pages/Home";
import Explore from "./pages/Explore";
import Library from "./pages/Library";
import BookDetails from "./pages/BookDetails";


function App() {

  return (

    <Routes>

      <Route path="/" element={<Home />} />

      <Route path="/explore" element={<Explore />} />

      <Route path="/library" element={<Library />} />

      <Route path="/book/:id" element={<BookDetails />} />

    </Routes>

  );

}

export default App;