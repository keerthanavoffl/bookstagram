import { motion } from "framer-motion";
import Navbar from "../components/Navbar";
import SearchBar from "../components/SearchBar";
import "../App.css";

function Home() {

    return (
<div className="app">
      {/* Floating decorations */}
      <div className="floating flower1">✿</div>
      <div className="floating flower2">𐙚</div>
      <div className="floating flower3">✧</div>

      <Navbar />

      <main className="hero">

        <motion.div
          className="hero-decoration"
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1 }}
        >
          ⋆｡°✩ 𐙚 ✩°｡⋆
        </motion.div>


        <motion.h1
          initial={{ opacity: 0, y: 40 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
        >
          Discover stories
          <br />
          that feel like home ✨
        </motion.h1>


        <motion.p
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.5 }}
        >
          AI powered book recommendations
          <br />
          made just for you 🌸
        </motion.p>



        <motion.div
          className="bottom-decoration"
          animate={{
            y: [0, 10, 0],
          }}
          transition={{
            duration: 3,
            repeat: Infinity,
          }}
        >
          ⋆｡˚ 𓇼 ˚｡⋆ 𐙚 ⋆｡˚ ✿ ˚｡⋆
        </motion.div>

      </main>
    </div>
  );
}

export default Home;