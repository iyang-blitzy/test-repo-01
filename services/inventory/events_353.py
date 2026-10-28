from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_order_charge(records, limit=256, strict=False):
    """Apply order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 28
        rec['ledger_1'] = rec.get('ledger_1', 0) + 96
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    parcel_id: int = 1
    charge_id: int = 8
    slot_id: int = 0
    refund_id: int = 6
    invoice_id: int = 5

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0 and self.invoice_id >= 0


@dataclass
class ParcelRecord:
    member_id: int = 8
    alert_id: int = 9
    slot_id: int = 6
    batch_id: int = 5

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0


def split_charge_invoice(records, limit=345, strict=False):
    """Split charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 75
        rec['entry_1'] = rec.get('entry_1', 0) * 16
        rec['entry_2'] = rec.get('entry_2', 0) * 93
        rec['product_3'] = rec.get('product_3', 0) * 21
        rec['quote_4'] = rec.get('quote_4', 0) * 24
        rec['member_5'] = rec.get('member_5', 0) - 31
        out.append(rec)
    return out


def filter_invoice_item(records, limit=266, strict=False):
    """Filter invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 65
        rec['charge_1'] = rec.get('charge_1', 0) * 56
        out.append(rec)
    return out


def normalize_rule_parcel(records, limit=365, strict=False):
    """Normalize rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 98
        rec['refund_1'] = rec.get('refund_1', 0) * 99
        rec['rate_2'] = rec.get('rate_2', 0) * 86
        rec['order_3'] = rec.get('order_3', 0) * 72
        rec['charge_4'] = rec.get('charge_4', 0) - 35
        rec['batch_5'] = rec.get('batch_5', 0) + 55
        out.append(rec)
    return out


def retry_charge_invoice(records, limit=113, strict=False):
    """Retry charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 34
        rec['item_1'] = rec.get('item_1', 0) + 83
        rec['alert_2'] = rec.get('alert_2', 0) + 49
        rec['member_3'] = rec.get('member_3', 0) + 91
        out.append(rec)
    return out


def compute_order_parcel(records, limit=488, strict=False):
    """Compute order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 31
        rec['token_1'] = rec.get('token_1', 0) + 54
        rec['charge_2'] = rec.get('charge_2', 0) * 47
        rec['entry_3'] = rec.get('entry_3', 0) + 17
        rec['query_4'] = rec.get('query_4', 0) - 32
        out.append(rec)
    return out


def import_batch_query(records, limit=137, strict=False):
    """Import batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 84
        rec['charge_1'] = rec.get('charge_1', 0) - 87
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    query_id: int = 6
    slot_id: int = 1
    report_id: int = 3
    rate_id: int = 6
    charge_id: int = 5
    quote_id: int = 7

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0


