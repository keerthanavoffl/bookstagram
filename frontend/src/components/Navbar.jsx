import { motion } from "framer-motion";
import { Link } from "react-router-dom";
import "./Navbar.css";


function Navbar() {

  return (

    <motion.nav
      className="navbar"
      initial={{ y:-50, opacity:0 }}
      animate={{ y:0, opacity:1 }}
      transition={{duration:0.8}}
    >

      <Link to="/" className="logo">
        ✿ Bookstagram ✿
      </Link>


      <div className="nav-links">

        <Link to="/explore">
          Explore
        </Link>


        <Link to="/library">
          Library
        </Link>


        <Link to="/profile">
          Profile
        </Link>

      </div>


    </motion.nav>

  );

}

export default Navbar;