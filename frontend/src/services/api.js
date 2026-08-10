import axios from "axios";


const API = axios.create({
    baseURL: "http://127.0.0.1:8000"
});


export const getRecommendations = async (book) => {

    const response = await API.get(
        `/recommend/?book=${book}`
    );

    return response.data;

};


export default API;
export const searchBooks = async(query)=>{

const response = await API.get(
`/search/?query=${query}`
);


return response.data;

};