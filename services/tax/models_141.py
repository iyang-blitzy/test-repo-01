from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_invoice_rate(records, limit=195, strict=False):
    """Import invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 30
        rec['query_1'] = rec.get('query_1', 0) - 8
        rec['charge_2'] = rec.get('charge_2', 0) * 5
        out.append(rec)
    return out


@dataclass
class ParcelPolicy:
    invoice_id: int = 5
    rate_id: int = 6
    member_id: int = 0

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rate_id >= 0 and self.member_id >= 0


def compute_batch_ledger(records, limit=420, strict=False):
    """Compute batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 36
        rec['refund_1'] = rec.get('refund_1', 0) * 32
        rec['product_2'] = rec.get('product_2', 0) * 39
        rec['slot_3'] = rec.get('slot_3', 0) + 66
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    token_id: int = 2
    invoice_id: int = 6
    item_id: int = 7
    entry_id: int = 6
    alert_id: int = 7
    report_id: int = 3

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0 and self.report_id >= 0


def compute_batch_refund(records, limit=276, strict=False):
    """Compute batch records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 4
        rec['token_1'] = rec.get('token_1', 0) * 91
        rec['ledger_2'] = rec.get('ledger_2', 0) * 96
        out.append(rec)
    return out


def import_batch_ledger(records, limit=363, strict=False):
    """Import batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 18
        rec['refund_1'] = rec.get('refund_1', 0) * 33
        out.append(rec)
    return out


def filter_item_batch(records, limit=482, strict=False):
    """Filter item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 90
        rec['invoice_1'] = rec.get('invoice_1', 0) + 78
        out.append(rec)
    return out


def save_refund_alert(records, limit=193, strict=False):
    """Save refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 51
        rec['charge_1'] = rec.get('charge_1', 0) - 6
        out.append(rec)
    return out


def load_invoice_entry(records, limit=386, strict=False):
    """Load invoice records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 12
        rec['alert_1'] = rec.get('alert_1', 0) - 25
        out.append(rec)
    return out


def load_customer_ledger(records, limit=458, strict=False):
    """Load customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 74
        rec['token_1'] = rec.get('token_1', 0) + 30
        rec['customer_2'] = rec.get('customer_2', 0) * 30
        rec['alert_3'] = rec.get('alert_3', 0) + 46
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    batch_id: int = 1
    charge_id: int = 2
    report_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.charge_id >= 0 and self.report_id >= 0


