
import React, { useEffect } from 'react';
import { useForm, Controller } from 'react-hook-form';
import {
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Button,
  TextField,
  Grid,
} from '@mui/material';

const ClubFormModal = ({ open, onClose, onSubmit, initialData }) => {
  const { handleSubmit, control, reset, formState: { errors } } = useForm({
    defaultValues: initialData || { name: '', teacher: '', price: '', capacity: '' }
  });

  useEffect(() => {
    if (initialData) {
      reset(initialData);
    } else {
      reset({ name: '', teacher: '', price: '', capacity: '' });
    }
  }, [initialData, reset]);

  const handleFormSubmit = (data) => {
    // Convert price and capacity to numbers before submitting
    const processedData = {
        ...data,
        price: Number(data.price),
        capacity: Number(data.capacity),
    };
    onSubmit(processedData);
  };

  return (
    <Dialog open={open} onClose={onClose} maxWidth="sm" fullWidth>
      <DialogTitle>{initialData ? 'Edit Club' : 'Add New Club'}</DialogTitle>
      <form onSubmit={handleSubmit(handleFormSubmit)}>
        <DialogContent>
          <Grid container spacing={2} sx={{ mt: 1 }}>
            <Grid item xs={12}>
              <Controller
                name="name"
                control={control}
                rules={{ required: 'Club name is required' }}
                render={({ field }) => (
                  <TextField {...field} label="Club Name" fullWidth error={!!errors.name} helperText={errors.name?.message} />
                )}
              />
            </Grid>
            <Grid item xs={12}>
              <Controller
                name="teacher"
                control={control}
                rules={{ required: 'Teacher name is required' }}
                render={({ field }) => (
                  <TextField {...field} label="Teacher" fullWidth error={!!errors.teacher} helperText={errors.teacher?.message} />
                )}
              />
            </Grid>
            <Grid item xs={12} sm={6}>
              <Controller
                name="price"
                control={control}
                rules={{
                  required: 'Price is required',
                  min: { value: 0, message: 'Price cannot be negative' },
                  pattern: { value: /^[0-9]*$/, message: 'Price must be a number' }
                }}
                render={({ field }) => (
                  <TextField {...field} type="number" label="Price (UZS)" fullWidth error={!!errors.price} helperText={errors.price?.message} />
                )}
              />
            </Grid>
            <Grid item xs={12} sm={6}>
              <Controller
                name="capacity"
                control={control}
                rules={{
                  required: 'Capacity is required',
                  min: { value: 1, message: 'Capacity must be at least 1' },
                  pattern: { value: /^[0-9]*$/, message: 'Capacity must be a whole number' }
                }}
                render={({ field }) => (
                  <TextField {...field} type="number" label="Capacity" fullWidth error={!!errors.capacity} helperText={errors.capacity?.message} />
                )}
              />
            </Grid>
          </Grid>
        </DialogContent>
        <DialogActions>
          <Button onClick={onClose}>Cancel</Button>
          <Button type="submit" variant="contained">
            {initialData ? 'Save Changes' : 'Add Club'}
          </Button>
        </DialogActions>
      </form>
    </Dialog>
  );
};

export default ClubFormModal;
