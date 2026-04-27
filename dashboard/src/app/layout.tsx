import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "House Price Prediction Dashboard",
  description: "FastAPI and Next.js dashboard for synthetic house price prediction.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

