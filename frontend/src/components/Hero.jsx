import {motion} from "framer-motion";
import "./Hero.css";


function Hero(){

return(

<section className="hero">


<div className="decor">

⋆｡°✩ 𐙚 ✩°｡⋆

</div>



<motion.h1

initial={{
opacity:0,
y:40
}}

animate={{
opacity:1,
y:0
}}

transition={{
duration:0.8
}}

>

Discover stories
<br/>
that feel like home ✨

</motion.h1>




<motion.p

initial={{
opacity:0
}}

animate={{
opacity:1
}}

transition={{
delay:0.4
}}

>

AI powered book recommendations
<br/>
made just for you 🌸

</motion.p>




<motion.button

whileHover={{
scale:1.08
}}

whileTap={{
scale:0.95
}}

>

Explore Books ✿

</motion.button>



<div className="bottom">

✿ ───── 𐙚 ───── ✿

</div>


</section>


)

}


export default Hero;