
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
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  FormHelperText,
} from '@mui/material';

const ChildFormModal = ({ open, onClose, onSubmit, initialData }) => {
  const { handleSubmit, control, reset, formState: { errors } } = useForm({
    defaultValues: initialData || { name: '', group: '', kindergarten: '', parentPhone: '', status: 'active' }
  });

  // Reset form when initialData changes (for editing)
  useEffect(() => {
    if (initialData) {
      reset(initialData);
    } else {
      reset({ name: '', group: '', kindergarten: '', parentPhone: '', status: 'active' });
    }
  }, [initialData, reset]);

  const handleFormSubmit = (data) => {
    onSubmit(data);
    onClose(); 
  };

  return (
    <Dialog open={open} onClose={onClose} maxWidth="sm" fullWidth>
      <DialogTitle>{initialData ? 'Edit Child' : 'Add New Child'}</DialogTitle>
      <form onSubmit={handleSubmit(handleFormSubmit)}>
        <DialogContent>
          <Grid container spacing={2} sx={{ mt: 1 }}>
            <Grid item xs={12}>
              <Controller
                name="name"
                control={control}
                rules={{ required: 'Name is required' }}
                render={({ field }) => (
                  <TextField {...field} label="Full Name" fullWidth error={!!errors.name} helperText={errors.name?.message} />
                )}
              />
            </Grid>
            <Grid item xs={12} sm={6}>
                <Controller
                    name="group"
                    control={control}
                    rules={{ required: 'Group is required' }}
                    render={({ field }) => (
                        <TextField {...field} label="Group" fullWidth error={!!errors.group} helperText={errors.group?.message} />
                    )}
                />
            </Grid>
            <Grid item xs={12} sm={6}>
              <Controller
                name="kindergarten"
                control={control}
                rules={{ required: 'Kindergarten is required' }}
                render={({ field }) => (
                  <TextField {...field} label="Kindergarten" fullWidth error={!!errors.kindergarten} helperText={errors.kindergarten?.message} />
                )}
              />
            </Grid>
            <Grid item xs={12} sm={6}>
              <Controller
                name="parentPhone"
                control={control}
                rules={{ required: 'Parent phone is required' }}
                render={({ field }) => (
                  <TextField {...field} label="Parent Phone" fullWidth error={!!errors.parentPhone} helperText={errors.parentPhone?.message} />
                )}
              />
            </Grid>
            <Grid item xs={12} sm={6}>
              <FormControl fullWidth error={!!errors.status}>
                <InputLabel>Status</InputLabel>
                <Controller
                  name="status"
                  control={control}
                  render={({ field }) => (
                    <Select {...field} label="Status">
                      <MenuItem value="active">Active</MenuItem>
                      <MenuItem value="inactive">Inactive</MenuItem>
                    </Select>
                  )}
                />
                {errors.status && <FormHelperText>{errors.status.message}</FormHelperText>}
              </FormControl>
            </Grid>
          </Grid>
        </DialogContent>
        <DialogActions>
          <Button onClick={onClose}>Cancel</Button>
          <Button type="submit" variant="contained">
            {initialData ? 'Save Changes' : 'Add Child'}
          </Button>
        </DialogActions>
      </form>
    </Dialog>
  );
};

export default ChildFormModal;
