

export default function zustandcounter(){
    const {count,increment,decrement}=usecounterstore();
    return <div>
        <h1 className="text-xl font-bold">zustandcontext counter</h1>
    </div>
}