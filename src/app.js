import UploadForm from './components/Uploadform';


function App() {

  return (
    <div className="min-h-screen bg-gray-50 p-6">
      <h1 className="text-3xl font-bold mb-6 text-center">Pharmacovigilance Monitor</h1>
      <UploadForm />
    </div>
  );

}

export default App;

// This is the main application component for a React application that serves as a Pharmacovigilance Monitor.
// It imports a custom `UploadForm` component and renders it within a styled container.
// The application uses Tailwind CSS for styling, providing a responsive and modern design.
// The `App` component includes a title and the upload form, which is likely used for submitting data related to pharmacovigilance monitoring. 
