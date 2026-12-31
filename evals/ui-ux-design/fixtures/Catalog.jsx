import { useState } from "react";

const books = [
  { title: "Atlas de las islas del sur", available: true },
  { title: "Atlas de los senderos del norte", available: false },
];

export default function Catalog() {
  const [onlyAvailable, setOnlyAvailable] = useState(false);
  return (
    <main>
      <h1>Resultados de «Atlas»</h1>
      <div style={{ display: "flex" }}>
        <aside style={{ width: 240, flexShrink: 0 }}>
          <label>
            <input type="checkbox" checked={onlyAvailable}
              onChange={event => setOnlyAvailable(event.target.checked)} />
            Disponibles
          </label>
        </aside>
        <section>
          {books.filter(book => !onlyAvailable || book.available).map(book => (
            <article key={book.title}>
              <h2>{book.title}</h2>
              <p>{book.available ? "Disponible" : "En préstamo"}</p>
              <button>Ver detalle</button>
            </article>
          ))}
        </section>
      </div>
    </main>
  );
}
