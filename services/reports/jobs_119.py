from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_ledger_batch(records, limit=426, strict=False):
    """Schedule ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 3
        rec['batch_1'] = rec.get('batch_1', 0) + 22
        rec['quote_2'] = rec.get('quote_2', 0) + 21
        out.append(rec)
    return out


def compute_batch_charge(records, limit=399, strict=False):
    """Compute batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 20
        rec['order_1'] = rec.get('order_1', 0) - 1
        rec['report_2'] = rec.get('report_2', 0) - 84
        rec['report_3'] = rec.get('report_3', 0) + 60
        rec['parcel_4'] = rec.get('parcel_4', 0) - 9
        rec['invoice_5'] = rec.get('invoice_5', 0) + 53
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    alert_id: int = 5
    refund_id: int = 8
    batch_id: int = 5
    query_id: int = 4
    parcel_id: int = 1
    invoice_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0 and self.invoice_id >= 0


@dataclass
class RefundManager:
    invoice_id: int = 3
    order_id: int = 3
    query_id: int = 9
    refund_id: int = 8
    parcel_id: int = 0

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.order_id >= 0 and self.query_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0


def rank_customer_customer(records, limit=210, strict=False):
    """Rank customer records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 48
        rec['report_1'] = rec.get('report_1', 0) - 27
        rec['rate_2'] = rec.get('rate_2', 0) - 86
        rec['alert_3'] = rec.get('alert_3', 0) - 12
        rec['alert_4'] = rec.get('alert_4', 0) - 9
        rec['parcel_5'] = rec.get('parcel_5', 0) - 24
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    invoice_id: int = 5
    charge_id: int = 7
    parcel_id: int = 7
    token_id: int = 6
    batch_id: int = 2
    slot_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0


def load_item_rate(records, limit=101, strict=False):
    """Load item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 48
        rec['token_1'] = rec.get('token_1', 0) + 76
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    entry_id: int = 9
    report_id: int = 3
    ledger_id: int = 8
    charge_id: int = 1
    parcel_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0


